# Descriptive statistics, sampling and probability in R

# 1. Same mean and SD, very different shapes (Anscombe's data) -------
sets <- list(
  "Set 1" = c(8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68),
  "Set 2" = c(9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74),
  "Set 3" = c(7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73)
)
print(sapply(sets, function(x) c(mean = mean(x), sd = sd(x), median = median(x))), digits = 3)

png("anscombe_histograms.png", width = 1200, height = 420, res = 130)
par(mfrow = c(1, 3), mar = c(4, 4, 2, 1))
for (name in names(sets)) {
  hist(sets[[name]], breaks = seq(2, 14, 2), ylim = c(0, 8),
       main = name, xlab = "Value", col = "#3B6EA5", border = "white")
}
invisible(dev.off())

# 2. Sampling error shrinks as sample size grows ---------------------
# Needs Trip_Advisor_Ratings.csv (course data, not included).
if (file.exists("Trip_Advisor_Ratings.csv")) {
  rating <- read.csv("Trip_Advisor_Ratings.csv")$Rating
  set.seed(6710)
  for (n in c(100, 1000, 5000)) {
    err <- mean(abs(mean(rating) - replicate(1000, mean(sample(rating, n)))))
    cat("n =", n, " average absolute error =", round(err, 3), "\n")
  }
}

# 3. Binomial: type O-negative donors (n = 20, p = 0.07) -------------
cat("P(2 or more)   =", round(1 - pbinom(1, 20, 0.07), 4), "\n")
cat("P(fewer than 4)=", round(pbinom(3, 20, 0.07), 4), "\n")
cat("Expected count =", 20 * 0.07, "\n")

# 4. Poisson: messages arriving at 8 per hour ------------------------
cat("P(5 in 1 hour)     =", round(dpois(5, 8), 4), "\n")
cat("P(10 in 1.5 hours) =", round(dpois(10, 12), 4), "\n")
cat("P(<3 in 30 min)    =", round(ppois(2, 4), 4), "\n")
