
import re


def detect_intent(message):
    if not isinstance(message, str):
        return "troubleshooting"

    # Normalize capitalization, apostrophes and punctuation
    text = message.lower().strip()
    text = text.replace("’", "'")
    text = re.sub(r"[^\w\s']", " ", text)
    text = " ".join(text.split())

    greetings = {
        "hello",
        "hi",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
        "hello there"
    }

    acknowledgments = {
        "thanks",
        "thank you",
        "thank you so much",
        "thanks for your help",
        "thank you for your help",
        "thank you very much",
        "thanks a lot",
        "i appreciate your help"
    }

    closure_phrases = {
        "i fixed it",
        "i fixed the problem",
        "i found the solution",
        "i resolved the issue",
        "the problem is resolved",
        "it works now",
        "it is working now",
        "it's working now",
        "everything works now",
        "never mind",
        "nevermind",
        "never mind i fixed it",
        "nevermind i fixed it",
        "never mind i found the solution",
        "nevermind i found the solution",
        "i no longer need help",
        "i don't need help anymore",
        "goodbye",
        "bye",
        "thanks goodbye"
    }

    if text in closure_phrases:
        return "closure"

    if text in greetings:
        return "greeting"

    if text in acknowledgments:
        return "acknowledgment"

    return "troubleshooting"
