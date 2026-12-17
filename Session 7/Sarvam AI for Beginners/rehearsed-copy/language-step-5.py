"""Translate a message with Sarvam AI.

python language.py in <text file>                    any Indian language -> English
python language.py out <text file> <language code>   English -> that language, e.g. mr-IN
"""
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from sarvamai import SarvamAI
from sarvamai.core.api_error import ApiError

MODEL = "sarvam-translate:v1"
LIMIT = 1000           # longest text we accept, in characters
TRANSLATE_PRICE = 2    # rupees per 1,000 characters
IDENTIFY_PRICE = 0.35  # rupees per 1,000 characters


def read_text(path):
    text = Path(path).read_text(encoding="utf-8-sig").strip()
    if not text:
        sys.exit(f"Error: {path} is empty.")
    if len(text) > LIMIT:
        sys.exit(f"Error: the text has {len(text)} characters. The limit is {LIMIT}.")
    return text


def connect():
    load_dotenv(Path(__file__).with_name(".env"))
    key = os.getenv("SARVAM_API_KEY")
    if not key:
        sys.exit("Error: no key found. Put it in .env, after SARVAM_API_KEY=")
    return SarvamAI(api_subscription_key=key)


def translate(client, text, source, target):
    if source == target:  # already in the right language
        return text
    return client.text.translate(
        input=text, source_language_code=source, target_language_code=target, model=MODEL
    ).translated_text


def main(args):
    if not (len(args) == 2 and args[0] == "in" or len(args) == 3 and args[0] == "out"):
        sys.exit(__doc__)
    text = read_text(args[1])
    client = connect()
    if args[0] == "in":
        language = client.text.identify_language(input=text).language_code
        if not language:
            sys.exit("Error: Sarvam could not tell which language this is.")
        translation = translate(client, text, language, "en-IN")
    else:
        language = args[2]
        translation = translate(client, text, "en-IN", language)
    price = 0 if language == "en-IN" else TRANSLATE_PRICE  # English needs no translation
    if args[0] == "in":
        price += IDENTIFY_PRICE
    result = {"language": language, "original": text, "translation": translation,
              "cost_rupees": round(len(text) / 1000 * price, 4)}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        main(sys.argv[1:])
    except FileNotFoundError as error:
        sys.exit(f"Error: I cannot find the file {error.filename}")
    except UnicodeDecodeError:
        sys.exit("Error: this file is not saved as UTF-8 text.")
    except ApiError as error:
        sys.exit(f"Error: Sarvam said no (code {error.status_code}): {error.body}")
    except Exception as error:
        sys.exit(f"Error: could not reach Sarvam ({type(error).__name__}).")
