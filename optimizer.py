import requests
import json

API_KEY = "YOUR_API_KEY"

def compress_code(code):
    url = "https://api.scaledown.xyz/compress/raw/"

    headers = {
        "x-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "context": code,
        "prompt": "Keep only the main function that returns a value. Remove all helper, debug, unused, or void functions. Remove comments and keep only core logic.",
        "scaledown": {
            "rate": "auto"
        }
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            data=json.dumps(payload),
            timeout=15
        )

        # Check HTTP status
        if response.status_code != 200:
            return f"API Error: Status Code {response.status_code}"

        # Convert response safely
        try:
            result = response.json()
        except:
            return "API Error: Invalid JSON response"

        results = result.get("results", {})

        if results.get("success") == True:
            return results.get("compressed_prompt", "No compressed prompt found")
        else:
            return "API Error: " + str(result)

    except requests.exceptions.Timeout:
        return "API Error: Request timed out"

    except requests.exceptions.RequestException as e:
        return f"Network Error: {e}"