# Descriptive statistics and the Empirical Rule for student exam scores
#
# Usage: Rscript descriptive_statistics.R Student_Performance.csv
# The CSV needs numeric columns Math, Reading and Writing.
# The course dataset is not included in this repository.

args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[1] else file.choose()
scores <- read.csv(path)

cat("Math mean:", mean(scores$Math), " median:", median(scores$Math), "\n")

# A larger standard deviation means the scores are more spread out
for (subject in c("Math", "Reading", "Writing")) {
  cat(subject, "standard deviation:", round(sd(scores[[subject]]), 2), "\n")
}

cat("\nMath quartiles\n")
print(quantile(scores$Math))

# Empirical Rule: about 95% of bell-shaped data lies within 2 standard deviations
limits <- mean(scores$Math) + c(-2, 2) * sd(scores$Math)
inside <- mean(scores$Math >= limits[1] & scores$Math <= limits[2])
cat("\n95% range:", round(limits, 2), "\n")
cat("Share of scores actually inside it:", round(100 * inside, 1), "%\n")
