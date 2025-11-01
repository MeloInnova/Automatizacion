curl https://api.deepseek.com/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer sk-94ce258a7e4a42f19df66a4336a0a850" \
  -d '{
        "model": "deepseek-chat",
        "messages": [
          {"role": "system", "content": "You are a helpful assistant."},
          {"role": "user", "content": "Dame 5 razones para seguir vivo"}
        ],
        "stream": false
      }'