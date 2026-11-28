# Safety Assessment — Agriculture RAG System

## 1. System Overview

This project implements a Retrieval-Augmented Generation (RAG) system that answers agricultural questions using a collection of PDF documents and a Gemini language model.

## 2. Risks Mitigated

| Risk | Mitigation |
|---|---|
| Prompt injection in retrieved documents | Treat retrieved content as untrusted data and use context delimiters. |
| System instruction manipulation | Keep system instructions separate from retrieved context. |
| Malicious model output | Validate outputs against known malicious patterns. |
| Unsupported answers | Request source citations and reject answers without citations. |
| Exposure of personal information | Scan documents for email addresses and phone numbers and redact them before external processing. |
| Untraceable information | Include source filenames in generated answers. |

## 3. Risks Accepted

- Prompt injection cannot be completely eliminated through prompt engineering.
- A malicious instruction may still influence model behaviour despite delimiters and system instructions.
- Basic output validation cannot guarantee factual correctness or verify citation authenticity.
- Regular expressions cannot detect every type of personal information.
- Retrieved documents may contain copyrighted material, and their reuse permissions may be unclear.
- AI-generated answers may contain inaccurate or misleading agricultural information.

## 4. Product-Level Mitigations

Before deploying this system in a real environment:

1. Use stronger input and output validation.
2. Verify citations against retrieved source documents.
3. Implement more comprehensive personal-data detection and redaction.
4. Maintain document provenance and licensing records.
5. Require human review for high-impact agricultural recommendations.
6. Restrict model access to external tools and sensitive operations.

## 5. Security Limitations

The implemented measures reduce risk but do not guarantee complete protection against prompt injection, privacy leakage, hallucinations or copyright violations.

The system is intended for educational and experimental use. Its answers should be verified against reliable agricultural sources before practical use.

## 6. Conclusion

This assessment demonstrates that RAG systems require security measures beyond retrieval accuracy. Context isolation, separate system instructions, output validation, privacy checks and source tracking help reduce risks, but ongoing testing and human oversight remain necessary.