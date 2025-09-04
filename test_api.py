from api_client import create_client_from_env


def main():
    client = create_client_from_env('api.ENV')
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Return a JSON with keys: ok=true, model name, and a short hello."},
    ]
    text, raw = client.chat_completion(messages, max_tokens=2048, temperature=0.5)
    print('=== MODEL RAW NAME ===')
    try:
        print(raw.get('model'))
    except Exception:
        print('unknown')
    print('=== TEXT ===')
    print(text)


if __name__ == '__main__':
    main()


