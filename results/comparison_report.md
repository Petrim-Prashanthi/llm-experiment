# LLM Experiment Comparison Report

## Summary

Six prompt types were tested with Gemini and Groq. Groq succeeded on all six requests and had an average response time of 1.16 seconds. Gemini succeeded on two of six requests; its successful requests averaged 251.84 seconds. These results favor Groq for reliability and latency in this experiment, but the sample is small and Gemini’s failures were API availability errors.

## Cost Comparison

Groq’s average estimated cost per successful request was $0.000145, compared with Gemini’s $0.000298. These estimates use the pricing values configured in the project and are based only on successful requests. They are not a guarantee of current provider pricing.

## Latency Comparison

Groq’s average response time was 1.16 seconds, while Gemini’s was 251.84 seconds. These averages include only successful requests. Gemini’s result is heavily affected by its two successful runs and long delays, so it should not be treated as a general performance benchmark.

## Findings and Recommendation

- Groq completed all six experiments; Gemini completed two and failed four due to API availability errors.
- Groq had lower average latency and estimated cost in this experiment.
- Gemini’s average quality score was higher, but it is based on only two successful responses. Groq’s average quality score was 4.5/5 across six responses.
- The sample is small, and the results reflect the tested models, prompts, and configured prices—not all models or workloads.

For this experiment, Groq is the more practical choice for an enterprise application that prioritizes reliability, speed, and estimated cost. Before production use, validate performance with a larger test set and check provider availability, current pricing, and data-handling requirements.