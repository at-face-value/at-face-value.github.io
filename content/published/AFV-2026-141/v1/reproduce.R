# Reconstruct the deterministic rewards in Dong and Bounthavong, ESM1 Appendix I.
# Mortality by age is from Supplementary Table S5. No package is required.
annual_female <- c(.00192454, .00204846, .00218307, .00232091, .00246127)
annual_male <- c(.00359717, .00377214, .00396381, .00415839, .00435253)
monthly_mortality <- .84 * (1 - (1 - annual_female)^(1/12)) +
    .16 * (1 - (1 - annual_male)^(1/12))
names(monthly_mortality) <- 39:43
baseline_days <- (8.3 * 955 + 8.6 * 888) / (955 + 888)
strategy <- data.frame(
    names = c("Topiramate", "Eptinezumab", "Erenumab"),
    day_reduction = c(4, 4.5, (5.86 * 383 + 3.2 * 312)/(383 + 312)),
    drug = c(25.6 / 60 * 28, 1722 / 3, 682),
    administration = c(0, (57.9 + 63.26)/3, 0),
    discontinuation = c(.079, .0091, .012),
    initial_response = c(.312, .62, .50),
    decision_tree_doses = c(5.5, 6, 6)
)
medical_cost <- 9 * 324.054 / 251.233 + 324.054 / 278.802 *
    (.84*(.013*1115 + .064*253 + .002*7364) +
     .16*(.007*1115 + .031*253 + .003*7364))
utility <- function(migraine_days) (.7938 - .0189 * migraine_days) / 12

project <- function(input, cycles, source, dt_utility, markov_offset, first_cycle_discount = 0) {
    on_days <- baseline_days - input$day_reduction
    cycle_cost <- c(input$drug + input$administration + on_days*medical_cost,
                    baseline_days*medical_cost, 0)
    cycle_qaly <- c(utility(on_days), utility(baseline_days), 0)
    initial_cost <- ((input$drug + input$administration)*input$decision_tree_doses +
                     6*on_days*medical_cost) / 1.015
    initial_qaly <- if (dt_utility) 6*cycle_qaly[1] / 1.015 else 0
    cohort <- c(input$initial_response, 1-input$initial_response, 0)
    total <- c(initial_cost, initial_qaly)
    for (period in seq_len(cycles)) {
        age <- floor(39.8 + period/12)
        death <- monthly_mortality[as.character(age)]
        new <- c(cohort[1]*(1-input$discontinuation-death),
                 cohort[1]*input$discontinuation + cohort[2]*(1-death),
                 cohort[3] + sum(cohort[1:2])*death)
        occupancy <- switch(source, start = cohort, midpoint = (cohort+new)/2, end = new)
        factor <- (1+.03/12)^(period-1+markov_offset+first_cycle_discount)
        total <- total + c(sum(occupancy*cycle_cost), sum(occupancy*cycle_qaly)) / factor
        cohort <- new
    }
    total
}

show <- function(label, cycles, source, dt_utility, offset, first_cycle_discount = 0) {
    totals <- t(vapply(seq_len(nrow(strategy)), function(i) {
        project(strategy[i,], cycles, source, dt_utility, offset, first_cycle_discount)
    }, numeric(2)))
    increments <- sweep(totals, 2, totals[1,], "-")
    cat(label, "\n", sep = "")
    for (i in seq_len(nrow(strategy))) {
        cat(sprintf("%s: cost %.6f, QALY %.8f, versus topiramate ICER %.2f\n",
                    strategy$names[i], totals[i,1], totals[i,2],
                    increments[i,1]/increments[i,2]))
    }
    for (wtp in c(50000, 100000, 150000)) {
        nmb <- wtp * increments[,2] - increments[,1]
        cat(sprintf("At %d: incremental NMB %s; maximum %s\n",
                    wtp, paste(round(nmb, 2), collapse = ", "),
                    strategy$names[which.max(nmb)]))
    }
}

show("Source timing, midpoint counts", 24, "midpoint", FALSE, 0)
show("Source timing, midpoint counts, first-cycle discount", 24, "midpoint", FALSE, 0, 1)
show("Source timing, start counts", 24, "start", FALSE, 0)
show("Source timing, end counts", 24, "end", FALSE, 0)
show("Add initial utility, carry source timing for later rewards", 24, "midpoint", TRUE, 0)
show("Add initial utility, offset later rewards by six cycles", 24, "midpoint", TRUE, 6)
show("Model 24 monthly-equivalent cycles including the decision tree", 18, "midpoint", TRUE, 6)
