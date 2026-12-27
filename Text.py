import os
import random
import re


class TextGenerator:
    def getRandomLineFromTxt(self, filename):
        path = os.path.join(os.path.dirname(__file__), 'text/%s.txt' % filename)
        with open(path, encoding="utf-8") as source:
            line = random.choice(list(source)).rstrip()
        # Keep internal apostrophes within a word, but title-case quoted words.
        return re.sub(r"[^\W\d_]+(?:['’][^\W\d_]+)*",
                      lambda word: word.group().capitalize(), line)

    def getAdjective(self):
        return self.getRandomLineFromTxt('adjectives')

    def getNoun(self):
        return self.getRandomLineFromTxt('nouns')

    def getJob(self):
        return self.getRandomLineFromTxt('jobs')

    def getWizardName(self):
        name = '%s %s %s' % (
            self.getAdjective(),
            self.getNoun(),
            self.getJob()
        )

        return name

    def randomEmoji(self):
        return self.getRandomLineFromTxt('emojis')

    def randomEmojiText(self):
        return self.getRandomLineFromTxt('emojitext')

    def getRandomTweetText(self):
        name = self.getWizardName()
        emoji = self.randomEmoji()
        emojiText = self.randomEmojiText()

        return u'✦ %s ✦\n%s: %s' % (name, emojiText, emoji)
