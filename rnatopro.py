from Bio.Data import CodonTable
print("available codon table are:")
for i in CodonTable.generic_by_name.keys():
    print("-",i)
codon=input("enter codon")
table = CodonTable.unambiguous_rna_by_name[codon]
p=input("do you want to see table for codon(y/n):")
if p=="y":
    print(table)
else:
    print("okay")
def rna_to_pro(seq):
    protein=''
    for i in range(0,len(seq),3):
        codon=seq[i:i+3]
        if len(codon)<3:
            break
        if codon in table.stop_codons:
            break
        amino_acid=table.forward_table.get(codon,"?")
        protein += amino_acid
    print(protein)
    return protein
rna_to_pro("AUGGCCAUGGCGCCCAGAACUGAGAUCAAUAGUACCCGUAUUAACGGGUGA")
