dna_sequences = {
    "Gene_1": "ATGCTAGCTTAA",
    "Gene_2": "ATGCCGTTAGGC",
    "Gene_3": "ATGAAATTTTGA",
    "Gene_4": "ATGCNGCTTAA"
}

valid_set = {}
invalid_set = {}
allowed = frozenset({'A','T','C','G'})

# for key in dna_sequences:
#     print(key, "returns",dna_sequences[key])

for key in dna_sequences: 
    has_invalid = not allowed <= set(dna_sequences[key])
    if not has_invalid:
        print("Valid DNA")
        valid_set[key] = dna_sequences[key]
    else:
        print("Invalid DNA")
        invalid_set[key] = dna_sequences[key]

print(f"{valid_set} are valid sequences and {invalid_set} are invalid")