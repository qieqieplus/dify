# Dify Plugin Daemon Inner APIs

This document lists all the "inner APIs" that are back-invoked by the Dify plugin daemon. These APIs provide a secure and consistent way for plugins to interact with the core Dify system.

| Method | Endpoint                             | Description                                            |
|--------|--------------------------------------|--------------------------------------------------------|
| POST   | `/invoke/llm`                        | Invoke LLM models through the plugin interface.        |
| POST   | `/invoke/llm/structured-output`      | Invoke LLM models with structured output.              |
| POST   | `/invoke/text-embedding`             | Invoke text embedding models.                          |
| POST   | `/invoke/rerank`                     | Invoke rerank models.                                  |
| POST   | `/invoke/tts`                        | Invoke text-to-speech models.                          |
| POST   | `/invoke/speech2text`                | Invoke speech-to-text models.                          |
| POST   | `/invoke/moderation`                 | Invoke moderation models.                              |
| POST   | `/invoke/tool`                       | Invoke tools through the plugin interface.             |
| POST   | `/invoke/parameter-extractor`        | Invoke the parameter extractor node.                   |
| POST   | `/invoke/question-classifier`      | Invoke the question classifier node.                   |
| POST   | `/invoke/app`                        | Invoke a Dify application.                             |
| POST   | `/invoke/encrypt`                    | Encrypt or decrypt data.                               |
| POST   | `/invoke/summary`                    | Invoke summary functionality.                          |
| POST   | `/upload/file/request`               | Request a signed URL for file upload.                  |
| POST   | `/fetch/app/info`                    | Fetch information about a Dify application.            |
