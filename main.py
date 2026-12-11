# The excuse, built from its parts so each beat reads on its own:
# the claim, the symptom, the 2 a.m. cause, and the 9:03 live demo.
SETUP = "it works on my machine"
SYMPTOM = "the checkout button only breaks on staging"
CAUSE = "because I hardcoded the test card 4242 at 2 a.m."
TRIGGER = "and Sara clicked pay live in front of the client at 9:03."

ENTRY = f"{SETUP} \u2014 {SYMPTOM} {CAUSE} {TRIGGER}"

print(ENTRY)
