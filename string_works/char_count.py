# text ="A man a plan a canal Panama"
# count =0
# for ch in text:
#     if ch.isalpha():
#         count +=1

# print(count)


def alphabet(text):
    count =0

    for ch in text:
        if ch.isalpha():
            count +=1

    return count

print(alphabet("A man a plan a canal Panama"))