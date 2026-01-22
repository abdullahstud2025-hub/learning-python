'''Write a program to fill in a letter template given below with name and date.'''

letter =  '''Dear <|Name|>
         You are selected!
          <|Date|>'''

print(letter.replace("<|Name|>","Arman").replace("<|Date|>","01_jan_2025"))

