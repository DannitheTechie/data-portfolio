# Hypothesis testing: is there evidence of a warming trend?
# Data: Climate.csv (course data, not included), 52 dates with
#   Hyear = year the record high was set
#   Lyear = year the record low was set

climate <- read.csv("Climate.csv")
n <- nrow(climate)

# 1. Is the record high more recent than the record low more than half the time?
x <- sum(climate$Hyear > climate$Lyear)
prop.test(x, n, p = 0.5, alternative = "greater", correct = FALSE)

# 2 and 3. Check assumptions, then one-sample t-tests against 1944.5
for (col in c("Hyear", "Lyear")) {
  png(paste0(col, "_checks.png"), width = 900, height = 420, res = 120)
  par(mfrow = c(1, 2))
  hist(climate[[col]], main = col, xlab = "Year")
  qqnorm(climate[[col]]); qqline(climate[[col]])
  invisible(dev.off())
}
t.test(climate$Hyear, mu = 1944.5, alternative = "greater")
t.test(climate$Lyear, mu = 1944.5, alternative = "less")
