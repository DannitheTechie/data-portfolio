# Multiple regression: predicting Old Faithful's dormant time after an eruption
# from the eruption length and the dormant time before it (all in minutes).
#
# Usage: Rscript multiple_regression.R Old_Faithful.csv
# The CSV needs the columns Eruption, Dormant.Before and Dormant.After.
# The course dataset is not included in this repository.

args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[1] else file.choose()
geyser <- read.csv(path)

model <- lm(Dormant.After ~ Eruption + Dormant.Before, data = geyser)
print(summary(model))

# Predict for a 3.0 minute eruption after 52 dormant minutes
print(predict(model, data.frame(Eruption = 3.0, Dormant.Before = 52)))

# Residuals should scatter evenly around zero if a linear model fits
png("residuals.png", width = 800, height = 500)
plot(fitted(model), resid(model), xlab = "Fitted", ylab = "Residual",
     main = "Residuals vs. fitted values")
abline(h = 0, lty = 2)
invisible(dev.off())
