class Solution:
    def mostWordsFound(self, sentences):
        maximum = 0

        for i in range(len(sentences)):
            count = 1

            for j in range(len(sentences[i])):
                if sentences[i][j] == " ":
                    count += 1

            if count > maximum:
                maximum = count

        return maximum
