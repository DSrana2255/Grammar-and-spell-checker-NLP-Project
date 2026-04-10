import language_tool_python


class SpellCheckerModule:
    def __init__(self):
        # Initialize LanguageTool (English US)
        self.tool = language_tool_python.LanguageTool('en-US')

    def correct_text(self, text):
        # Clean input text
        text = text.strip().replace("\n", " ")

        # Step 1: Detect grammar + spelling issues
        matches = self.tool.check(text)

        # Step 2: Auto-correct full text
        corrected_text = language_tool_python.utils.correct(text, matches)

        # Step 3: Extract only spelling-related mistakes
        detailed_errors = []

        for match in matches:
            # FIX: use rule_id instead of ruleId
            if "MORFOLOGIK" in match.rule_id:

                wrong_word = text[match.offset: match.offset + match.error_length]

                detailed_errors.append({
                    "wrong_word": wrong_word,
                    "suggestion": match.replacements[0] if match.replacements else "No suggestion",
                    "message": match.message
                })

        # Return results
        return corrected_text, detailed_errors, len(detailed_errors)