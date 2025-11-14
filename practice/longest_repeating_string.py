# "Implement a Java function findLongestRepeatingSubstring(String s)
# that returns the longest substring of s which occurs at least twice. Note that the occurrences of the substring
# may overlap."
#
#
# Example: s = "ababa"
# Expected Output: "aba"
# abcab
# ab

def longest_substring(s):
    result=[]
    result.append(s[0])
    for i in range(1,len(s)):

        a="".join(result)
        if a in s[i:]:
            result.append(s[i])
            continue
        elif a not in s[i-1:]:
            result=result[:-1]

        return "".join(result)




s="ababa"
# s="abcab"
output=longest_substring(s)
print(output)