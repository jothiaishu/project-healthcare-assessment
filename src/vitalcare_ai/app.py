from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from .orchestrator import VitalCareAssistant

assistant = VitalCareAssistant()

OPENAPI_SPEC = {
    "openapi": "3.0.3",
    "info": {
        "title": "VitalCare AI Reference API",
        "version": "1.0.0",
        "description": "Reference API for a cloud-agnostic healthcare AI assistant demo with retrieval, guardrails, citations, model routing, and escalation.",
    },
    "servers": [{"url": "http://127.0.0.1:8080"}],
    "paths": {
        "/health": {
            "get": {
                "summary": "Health check",
                "responses": {
                    "200": {
                        "description": "Service is running",
                        "content": {
                            "application/json": {
                                "schema": {"$ref": "#/components/schemas/HealthResponse"}
                            }
                        },
                    }
                },
            }
        },
        "/ask": {
            "get": {
                "summary": "Ask the VitalCare AI assistant",
                "description": "Submits a question to the reference assistant. The response includes grounded answer text, citations, escalation status, model route, and guardrail findings.",
                "parameters": [
                    {
                        "name": "q",
                        "in": "query",
                        "required": True,
                        "description": "Question or prompt to evaluate.",
                        "schema": {"type": "string"},
                        "example": "What is my telehealth benefit?",
                    },
                    {
                        "name": "role",
                        "in": "query",
                        "required": False,
                        "description": "User role used for model routing.",
                        "schema": {
                            "type": "string",
                            "enum": ["member", "physician", "nurse", "claims_examiner"],
                            "default": "member",
                        },
                    },
                ],
                "responses": {
                    "200": {
                        "description": "Assistant response",
                        "content": {
                            "application/json": {
                                "schema": {"$ref": "#/components/schemas/AskResponse"}
                            }
                        },
                    }
                },
            }
        },
    },
    "components": {
        "schemas": {
            "HealthResponse": {
                "type": "object",
                "properties": {
                    "status": {"type": "string", "example": "ok"},
                    "service": {"type": "string", "example": "vitalcare-ai-reference"},
                },
            },
            "GuardrailFinding": {
                "type": "object",
                "properties": {
                    "code": {"type": "string", "example": "clinical_high_risk"},
                    "severity": {"type": "string", "example": "high"},
                    "message": {"type": "string"},
                },
            },
            "AskResponse": {
                "type": "object",
                "properties": {
                    "request_id": {"type": "string", "format": "uuid"},
                    "answer": {"type": "string"},
                    "citations": {
                        "type": "array",
                        "items": {"type": "string"},
                        "example": ["VC-BEN-203"],
                    },
                    "escalated": {"type": "boolean"},
                    "model_route": {"type": "string", "example": "low-cost-member-service-model"},
                    "findings": {
                        "type": "array",
                        "items": {"$ref": "#/components/schemas/GuardrailFinding"},
                    },
                },
            },
            "ErrorResponse": {
                "type": "object",
                "properties": {"error": {"type": "string", "example": "not_found"}},
            },
        }
    },
}

SWAGGER_UI = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>VitalCare AI Reference API Docs</title>
  <link rel="stylesheet" href="https://unpkg.com/swagger-ui-dist@5/swagger-ui.css">
</head>
<body>
  <div id="swagger-ui"></div>
  <script src="https://unpkg.com/swagger-ui-dist@5/swagger-ui-bundle.js"></script>
  <script>
    window.onload = () => {
      window.ui = SwaggerUIBundle({
        url: '/openapi.json',
        dom_id: '#swagger-ui',
        deepLinking: true,
        presets: [SwaggerUIBundle.presets.apis],
        layout: 'BaseLayout'
      });
    };
  </script>
</body>
</html>
""".strip()


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path in ("/", "/docs"):
            self._html(SWAGGER_UI)
            return
        if parsed.path == "/openapi.json":
            self._json(OPENAPI_SPEC)
            return
        if parsed.path == "/health":
            self._json({"status": "ok", "service": "vitalcare-ai-reference"})
            return
        if parsed.path == "/ask":
            params = parse_qs(parsed.query)
            prompt = params.get("q", [""])[0]
            role = params.get("role", ["member"])[0]
            answer = assistant.answer(prompt, user_role=role)
            self._json(
                {
                    "request_id": answer.request_id,
                    "answer": answer.text,
                    "citations": answer.citations,
                    "escalated": answer.escalated,
                    "model_route": answer.model_route,
                    "findings": [finding.__dict__ for finding in answer.findings],
                }
            )
            return
        self._json({"error": "not_found"}, status=404)

    def log_message(self, format: str, *args) -> None:
        return

    def _json(self, payload: dict, status: int = 200) -> None:
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _html(self, markup: str, status: int = 200) -> None:
        body = markup.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main() -> None:
    server = ThreadingHTTPServer(("127.0.0.1", 8080), Handler)
    print("VitalCare reference API running at http://127.0.0.1:8080")
    print("Swagger UI available at http://127.0.0.1:8080/docs")
    server.serve_forever()


if __name__ == "__main__":
    main()
