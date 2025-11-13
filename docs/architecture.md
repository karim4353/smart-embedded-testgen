# Architecture

ingest -> nlp_parser -> test_generator -> test_verifier (simulator) -> feedback_trainer -> exporter

See modules:
- backend/nlp_parser.py
- backend/test_generator.py
- simulator/core_sim.py
- backend/feedback_trainer.py

ASCII diagram:
[Spec Files] --> [NLP Parser] --> [Test Generator] --> [Simulator/Test Verifier] --> [Feedback Trainer] --> [Exporter / UI / API]
