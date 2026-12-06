# 8. Pilot response-curve estimate

Data collection has proceeded without an estimate to show which measures and what timing precision actually matter. Before large new transcription:

1. **Estimate on VNDBA 1969.** Use the 2,477-row pilot, or the 1964 and 1969 analysis file once restored. Estimate the scalar response of each side to damage suffered in the preceding window, at several window lengths (30 minutes, 2 hours, half-day, day) and within province-days.
2. **Add the second dimension where available.** Use structure, vehicle, food and fuel loss, or the TIRSA link from step 4, to form a two-dimensional response with off-diagonal terms. Report the standard errors honestly. Expect them to be large.
3. **Test timing sensitivity.** Coarsen clocks to hour and to half-day and re-estimate. If results barely change, hour precision is enough and collection can target hour-level sources. If they collapse, minute clocks are essential.
4. **Test tie handling.** Compare dropping tied clocks with random tie-breaking and with treating ties as simultaneous.
5. Write up which data features drive identification, and revise the gates in the [switching rules](../subdaily/priority-conflicts/README.md) accordingly.
