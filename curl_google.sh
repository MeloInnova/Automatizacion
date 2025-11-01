curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent" \
  -H 'Content-Type: application/json' \
  -H 'X-goog-api-key: AIzaSyBzJdmVYOmEHIIv-odtWWjLy4DFIOrdJfQ' \
  -X POST \
  -d '{
    "contents": [
      {
        "parts": [
          {
            "text": "crea un poema"
          }
        ]
      }
    ]
  }'