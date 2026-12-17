"""Translate a message with Sarvam AI.

python language.py in <text file>                    any Indian language -> English
python language.py out <text file> <language code>   English -> that language, e.g. mr-IN
python language.py listen <audio file>               speech -> text -> English
"""
import json
import os
import re
import sys
from pathlib import Path

from dotenv import load_dotenv
from sarvamai import SarvamAI
from sarvamai.core.api_error import ApiError

MODEL = "sarvam-translate:v1"
LIMIT = 1000           # longest text we accept, in characters
TRANSLATE_PRICE = 2    # rupees per 1,000 characters
IDENTIFY_PRICE = 0.35  # rupees per 1,000 characters
PRIVATE = re.compile(r"""
    (?<![A-Za-z0-9]) [A-Za-z]{5}[ -]?\d{4}[ -]?[A-Za-z] (?![A-Za-z0-9])  # PAN
  | (?<!\d) \d{4}(?:[ -]\d{4}){2,3} (?!\d)                    # Aadhaar or account, in fours
  | (?<!\d) (?:\+?91[ -]?|0)? (?![0-5])\d{5}[ -]?\d{5} (?!\d)  # mobile: 98765 43210
  | (?<!\d) (?:\d{3}[ -]\d{3}[ -]\d{4}|\d{4}[ -]\d{3}[ -]\d{3}) (?!\d)  # mobile, other gaps
  | (?<![\d,]) 0\d{2,4}[ -]?\d{6,8} (?!\d)                    # landline: 080-26543210
  | (?<!\d) \d{9,18} (?!\d)                                   # account or Aadhaar, no gaps
""", re.VERBOSE)      # money such as 1,50,000 has commas or fewer digits, so it stays


def check(text):
    if not text:
        sys.exit("Error: there are no words in this file.")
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
    if not args or len(args) != {"in": 2, "out": 3, "listen": 2}.get(args[0]):
        sys.exit(__doc__)
    client = connect()
    path = Path(args[1])
    if args[0] == "listen":
        with path.open("rb") as audio:
            heard = client.speech_to_text.transcribe(
                file=audio, model="saaras:v4", mode="transcribe", language_code="unknown")
        text, language = check(heard.transcript.strip()), heard.language_code
    else:
        text = check(path.read_text(encoding="utf-8-sig").strip())
    sent = PRIVATE.sub("[hidden]", text)  # only this version goes to Sarvam
    if args[0] == "in":
        language = client.text.identify_language(input=sent).language_code
    if args[0] == "out":
        language = args[2]
        translation = translate(client, sent, "en-IN", language)
    elif language:
        translation = translate(client, sent, language, "en-IN")
    else:
        sys.exit("Error: Sarvam could not tell which language this is.")
    price = 0 if language == "en-IN" else TRANSLATE_PRICE  # English needs no translation
    if args[0] == "in":
        price += IDENTIFY_PRICE
    result = {"language": language, "original": text, "sent": sent, "translation": translation,
              "cost_rupees": round(len(sent) / 1000 * price, 4)}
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
