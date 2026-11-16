class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        bulls = 0
        cows = 0

        secret_character = {}
        guess_character = {}

        for s, g in zip(secret, guess):
            if s == g:
                bulls += 1
            else:
                if s not in secret_character:
                    secret_character[s] = 0
                secret_character[s] += 1

                if g not in guess_character:
                    guess_character[g] = 0
                guess_character[g] += 1

        for key in guess_character.keys():
            if key not in secret_character:
                continue
            cows += min(guess_character[key], secret_character[key])
        
        return f"{bulls}A{cows}B"