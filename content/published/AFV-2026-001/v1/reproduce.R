# Doran et al. (2016), Table 2, QLD pre/post; Table 6, NSW baseline.
# Kinchin & Doran (2017), Tables 7 and 8, annual Australian baseline.
options(digits = 10)
pre <- 207; post <- 222
exposure_pre <- 708950; exposure_post <- 841425
rr <- (post / exposure_post) / (pre / exposure_pre)
p <- binom.test(post, pre + post)$conf.int
exact <- (p / (1 - p)) * exposure_pre / exposure_post
wald <- exp(log(rr) + c(-1, 1) * qnorm(.975) * sqrt(1/pre + 1/post))
bcr <- c(NSW = 3657846 / 800000, National = 61259276 / 40973427)
z <- qnorm(.975) * c(-1, 1)
pre_limits <- (pre + z * sqrt(pre)) / exposure_pre
post_limits <- (post + z * sqrt(post)) / exposure_post
print(list(RR = rr, pre_marginal_per_100000 = 1e5 * pre_limits,
           post_marginal_per_100000 = 1e5 * post_limits,
           post_pre_marginal_limits = post_limits / pre_limits,
           exact_95 = exact, log_Wald_95 = wald, central_BCR = bcr,
           signed_effect_only_BCR = outer(bcr, (1 - rev(exact)) / (1 - rr)),
           break_even_reduction = (1 - rr) / bcr))
stopifnot(round(rr, 3) == .904, exact[1] < 1, exact[2] > 1)
