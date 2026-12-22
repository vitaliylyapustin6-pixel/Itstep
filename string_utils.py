def delete_signs(text: str):
    word = list(text)
    for row in word:
        if row in ',.?!;::':
            word.remove(row)
    result = ''.join(word)
    print(result)
    return word


def count_vowels(text_vowel: str):
    vowels = "аеєиіїоуюя"
    vowels_count = 0
    for row in text_vowel.lower():
        if row in vowels:
            vowels_count += 1
    print(vowels_count)
    return vowels_count

def palindrome(text_palindrome: str):
    total = []
    count = 0
    for row in reversed(text_palindrome):
        if row == text_palindrome[count]:
            count += 1
            total.append(row)
    sh = ''.join(total)
    if text_palindrome == sh:
        print('Это полиндром!')
    else:
        print('Это не полидром!')

def main():
    if __name__ == '__main__':
        func_name = input("Введіть назву функції (delete_signs, count_vowels, palindrome): ")
        user_text = input("Введіть рядок: ")

        if func_name == "delete_signs":
            print(delete_signs(user_text))
        elif func_name == "count_vowels":
            print(count_vowels(user_text))
        elif func_name == "palindrome":
            print(palindrome(user_text))
        else:
            print("Невідома назва функції")
main()
