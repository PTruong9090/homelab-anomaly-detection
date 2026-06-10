## V1: Batch Isolation Forest Baseline

The first version of this project uses Prometheus metrics collected from my media server over a two-week period. A Python export script queries the Prometheus HTTP API and writes selected infrastructure metrics to `metrics.csv`.

The model uses an unsupervised Isolation Forest to detect unusual combinations of CPU usage, memory usage, and network traffic. The output file `scored_metrics.csv` contains the original metric values, the model prediction, and an anomaly score for each timestamp.

This batch baseline is intentionally simple. It establishes the data extraction, feature engineering, model scoring, and result inspection workflow before extending the system into a real-time Kafka/Spark streaming pipeline.