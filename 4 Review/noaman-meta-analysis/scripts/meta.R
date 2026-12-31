# Random-effects meta-analysis from one CSV. Needs R and the package metafor.
#
#   Rscript meta.R data.csv output_folder MEASURE
#
# Every sheet needs the column `study`; `group` is optional (subgroups). Other columns by MEASURE:
#   RR OR RD   events1 n1 events2 n2
#   MD SMD     mean1 sd1 n1 mean2 sd2 n2
#   RATIO      est low high    a ratio (HR, OR, RR) with its 95% CI
#   DIFF       est low high    a difference with its 95% CI
#   PROP       events n        a proportion
#
# Model: REML; Hartung-Knapp interval when tau2 > 0 and there are more than 2 studies, otherwise Wald (Cochrane Handbook, ch. 10).

args <- commandArgs(TRUE)
if (length(args) != 3) stop("Use: Rscript meta.R data.csv output_folder MEASURE", call. = FALSE)
if (!requireNamespace("metafor", quietly = TRUE)) stop('Install the package first: install.packages("metafor")', call. = FALSE)
suppressPackageStartupMessages(library(metafor))

halt <- function(...) stop(paste0(...), call. = FALSE)
measure <- toupper(args[3])
columns <- list(RR = c("events1", "n1", "events2", "n2"), MD = c("mean1", "sd1", "n1", "mean2", "sd2", "n2"),
                RATIO = c("est", "low", "high"), PROP = c("events", "n"))
columns$OR <- columns$RD <- columns$RR
columns$SMD <- columns$MD
columns$DIFF <- columns$RATIO
if (!measure %in% names(columns)) halt("Unknown measure ", measure, ". Choose from ", paste(names(columns), collapse = ", "), ".")
need <- columns[[measure]]

# ---------- read and check: stop on a bad row, never drop it quietly ----------
d <- read.csv(args[1], strip.white = TRUE, fileEncoding = "UTF-8-BOM", stringsAsFactors = FALSE)
missing <- setdiff(c("study", need), names(d))
if (length(missing)) halt("Missing column(s): ", paste(missing, collapse = ", "))
check <- function(bad, why) if (any(bad)) halt(why, ": ", paste(d$study[bad], collapse = "; "))
for (k in need) {
  num <- suppressWarnings(as.numeric(d[[k]]))
  check(is.na(num), paste0("Empty or not a number in column ", k))
  d[[k]] <- num
}
check(duplicated(d$study), "The same study appears twice. Use one row per study, or a different name for separate groups of people")
if (nrow(d) < 2) halt("At least 2 studies are needed.")
if (measure %in% c("RR", "OR", "RD"))
  check(d$events1 < 0 | d$events2 < 0 | d$events1 > d$n1 | d$events2 > d$n2 | d$n1 <= 0 | d$n2 <= 0, "Events outside 0 to n")
if (measure == "PROP") check(d$events < 0 | d$events > d$n | d$n <= 0, "Events outside 0 to n")
if (measure %in% c("MD", "SMD")) check(d$sd1 <= 0 | d$sd2 <= 0 | d$n1 < 2 | d$n2 < 2, "SD must be above 0 and n at least 2")
if (measure %in% c("RATIO", "DIFF")) check(!(d$low < d$est & d$est < d$high), "Estimate is not inside its interval")
if (measure == "RATIO") check(d$low <= 0, "A ratio must be above 0")

# ---------- effect sizes ----------
notes <- character()
es <- switch(measure,
  RR = , OR = , RD = escalc(measure, ai = events1, n1i = n1, ci = events2, n2i = n2, data = d, drop00 = measure != "RD"),
  MD = , SMD = escalc(measure, m1i = mean1, sd1i = sd1, n1i = n1, m2i = mean2, sd2i = sd2, n2i = n2, data = d),
  PROP = escalc("PLO", xi = events, ni = n, data = d),
  { f <- if (measure == "RATIO") log else identity
    d$yi <- f(d$est)
    d$vi <- ((f(d$high) - f(d$low)) / (2 * qnorm(0.975)))^2
    off <- abs(d$yi - (f(d$low) + f(d$high)) / 2) > 0.15 * (f(d$high) - f(d$low))
    if (any(off)) notes <- c(notes, paste("CHECK for a typing error, the estimate is far from the middle of its interval:", paste(d$study[off], collapse = "; ")))
    d })
if (any(is.na(es$yi))) {                                   # no events in either group: no information on a ratio
  notes <- c(notes, paste("Left out, no events in either group:", paste(es$study[is.na(es$yi)], collapse = "; ")))
  es <- es[!is.na(es$yi), ]
  if (nrow(es) < 2) halt("Fewer than 2 studies have usable numbers.")
}
if (measure %in% c("RR", "OR") && any(es$events1 == 0 | es$events2 == 0))
  notes <- c(notes, "Some groups have zero events (0.5 was added). With many zeros use Mantel-Haenszel or a binomial model instead.")

fit <- function(x) {
  r <- rma(yi, vi, data = x, method = "REML", slab = x$study, control = list(maxiter = 1000, stepadj = 0.5))
  if (r$tau2 > 0 && r$k > 2) r <- update(r, test = "knha")
  r
}
back <- switch(measure, RR = , OR = , RATIO = exp, PROP = plogis, identity)
label <- c(RR = "Risk ratio", OR = "Odds ratio", RD = "Risk difference", MD = "Mean difference", SMD = "Standardised mean difference (Hedges g)",
           RATIO = "Ratio", DIFF = "Difference", PROP = "Proportion")[[measure]]
show <- function(x) formatC(x, format = "f", digits = 3)

res <- fit(es)
p <- predict(res)
het <- confint(res)$random

# ---------- write ----------
dir.create(args[2], recursive = TRUE, showWarnings = FALSE)
out <- function(name) file.path(args[2], name)
line <- function(r) sprintf("%s (95%% CI %s to %s)", show(back(as.numeric(r$b))), show(back(r$ci.lb)), show(back(r$ci.ub)))

text <- c(
  paste0(label, ", ", res$k, " studies"),
  paste("Pooled effect:      ", line(res)),
  if (measure != "PROP") paste("p-value:            ", format.pval(res$pval, digits = 3, eps = 0.001)),
  if (res$tau2 > 0 && res$k > 2) paste("Prediction interval:", show(back(p$pi.lb)), "to", show(back(p$pi.ub)), if (res$k < 10) "(few studies: unstable)"),
  sprintf("tau2:                %.4f (95%% CI %.4f to %.4f)", res$tau2, het["tau^2", "ci.lb"], het["tau^2", "ci.ub"]),
  sprintf("I2:                  %.1f%% (95%% CI %.1f to %.1f)", res$I2, het["I^2(%)", "ci.lb"], het["I^2(%)", "ci.ub"]),
  sprintf("Q:                   %.2f, df %d, p %s", res$QE, res$k - 1, format.pval(res$QEp, digits = 3, eps = 0.001)),
  paste("Model:               random effects, REML,", if (res$test == "knha") "Hartung-Knapp interval" else "Wald interval"),
  paste0("Software:            R ", getRversion(), ", metafor ", packageVersion("metafor")))

loo <- do.call(rbind, lapply(seq_len(res$k), function(i) if (res$k > 2) {
  r <- fit(es[-i, ])
  data.frame(left_out = es$study[i], effect = back(as.numeric(r$b)), low = back(r$ci.lb), high = back(r$ci.ub), I2 = r$I2)
}))
if (!is.null(loo)) {
  write.csv(loo, out("leave_one_out.csv"), row.names = FALSE)
  text <- c(text, sprintf("Leave one out:       effect stays between %s and %s", show(min(loo$effect)), show(max(loo$effect))))
  none <- if (measure %in% c("RR", "OR", "RATIO")) 1 else 0
  sure <- function(lo, hi) lo > none | hi < none
  flip <- loo$left_out[sure(loo$low, loo$high) != sure(back(res$ci.lb), back(res$ci.ub))]
  if (measure != "PROP" && length(flip)) text <- c(text, paste("  Conclusion changes without:", paste(flip, collapse = "; ")))
}

if ("group" %in% names(es) && length(unique(es$group)) > 1) {
  text <- c(text, "", "Subgroups")
  for (g in unique(es$group)) {
    x <- es[es$group == g, ]
    text <- c(text, if (nrow(x) > 1) paste0("  ", g, ", ", nrow(x), " studies: ", line(fit(x))) else paste0("  ", g, ": 1 study, not pooled"))
  }
  between <- rma(yi, vi, mods = ~ factor(group), data = es, method = "REML", test = "knha", control = list(maxiter = 1000, stepadj = 0.5))
  text <- c(text, paste("  Difference between groups: p", format.pval(between$QMp, digits = 3, eps = 0.001)))
}

if (res$k >= 10 && measure != "PROP") {
  egger <- regtest(res)
  text <- c(text, "", paste("Small-study effects (Egger-type test): p", format.pval(egger$pval, digits = 3, eps = 0.001)))
  png(out("funnel.png"), width = 2000, height = 1700, res = 300)
  funnel(res, xlab = label, atransf = if (identical(back, identity)) FALSE else back)
  invisible(dev.off())
} else if (measure != "PROP") text <- c(text, "", "Funnel plot and Egger test left out: they need at least 10 studies.")
if (length(notes)) text <- c(text, "", notes)

weights <- data.frame(study = es$study, effect = back(es$yi), low = back(es$yi - qnorm(0.975) * sqrt(es$vi)), high = back(es$yi + qnorm(0.975) * sqrt(es$vi)),
                      weight_percent = as.numeric(weights(res)))
write.csv(weights, out("studies.csv"), row.names = FALSE)

draw <- function() {
  par(mar = c(4.5, 1, 1, 1))
  forest(res, atransf = if (identical(back, identity)) FALSE else back, addpred = res$tau2 > 0 && res$k > 2, header = c("Study", paste0(label, " [95% CI]")), xlab = label,
         showweights = TRUE, refline = if (measure == "PROP") NA else 0, mlab = sprintf("Random effects, I2 = %.0f%%", res$I2))
}
high <- 2.2 + 0.28 * res$k
png(out("forest.png"), width = 9, height = high, units = "in", res = 300); draw(); invisible(dev.off())
pdf(out("forest.pdf"), width = 9, height = high); draw(); invisible(dev.off())
writeLines(text, out("results.txt"))
cat(text, sep = "\n")
