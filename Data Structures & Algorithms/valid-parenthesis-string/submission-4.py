class Solution:
    def checkValidString(self, s: str) -> bool:
        parenCt = 0
        asterickCt = 0
        for ch in s:
            if ch=='(':
                parenCt+=1
            elif ch==')':
                parenCt-=1
            else:
                asterickCt+=1
            if parenCt<0 and asterickCt==0:
                return False
            elif parenCt<0:
                parenCt=0
                asterickCt-=1
        print('passFront')
        parenCt, asterickCt = 0,0
        for i in range(len(s)-1, -1, -1):
            if s[i]==')':
                parenCt+=1
            elif s[i]=='(':
                parenCt-=1
            else:
                asterickCt+=1
            if parenCt<0 and asterickCt==0:
                return False
            elif parenCt<0:
                parenCt=0
                asterickCt-=1
        return True