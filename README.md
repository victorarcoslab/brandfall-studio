# Brandfall studio

Automation behind the Brandfall channel: short business documentaries about how famous companies rose, fell and what they missed.

A set of small Python agents (topic research, script writing, narration, illustration, SEO, quality review,
publishing) runs on a schedule in GitHub Actions. This repository holds the code only. Scripts, topics, metrics and
run logs are kept encrypted outside the source tree (`nuvem/state.py`), media in the Actions cache and credentials
in repository secrets. Comments and agent instructions are partly in Portuguese.
