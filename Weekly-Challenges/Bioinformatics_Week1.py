

sequences = [
    "ATGCGTACCGTA",
    "GCGCGCATGC",
    "ATATTTAAAT",
    "ATGCNGCTA",
    "GGCCATGGCC"
]

A_list = 0
T_List = 0
C_List = 0
G_List = 0
Sequences_count = {'A':0,'T':0,'C':0,'G':0}
Length_check = 0

for dna in sequences:
    G_List = dna.count('G')
    T_List = dna.count('T')
    C_List = dna.count('C')
    A_List = dna.count('A')
    Sequences_count['A'] = Sequences_count['A'] + A_List
    Sequences_count['T'] = Sequences_count['T'] + T_List 
    Sequences_count['C'] = Sequences_count['C'] + C_List    
    Sequences_count['G'] = Sequences_count['G'] + G_List
    Length_check = Length_check + len(dna) 

print(Sequences_count)
print(Length_check)
G_percentage = Sequences_count['G']/Length_check
C_percentage = Sequences_count['C']/Length_check

T_percentage = T_List/Length_check
C_percentage = C_List/Length_check
A_percentage = A_List/Length_check

GC_content = G_percentage + C_percentage

allowed = frozenset({'A','T','C','G'})
    
has_invalid = not allowed <= set(sequences)
if not has_invalid:
    print("Valid DNA")
else:
    print("Invalid DNA")

'Single DNA Set'

# print(f'''
# A: {A_List}, {A_percentage}%
# T: {T_List}, {T_percentage}%
# C: {C_List}, {C_percentage}%
# G: {G_List}, {G_percentage}%

# GC: {GC_content}%

# Valid: {not has_invalid}
# ''')

'Multiple Sequences ' 
print(f'''
A: {Sequences_count['A']}, {A_percentage}%
T: {Sequences_count['T']}, {T_percentage}%
C: {Sequences_count['C']}, {C_percentage}%
G: {Sequences_count['G']}, {G_percentage}%

GC: {GC_content}%

Valid: {not has_invalid}
''')

