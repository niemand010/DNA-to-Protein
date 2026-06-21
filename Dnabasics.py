def transkription(DNA):
    global rna1
    Komplimentär = 1
    rna4 = DNA.replace("A", "U")
    rna3 = rna4.replace("T","A")
    rna2 = rna3.replace("C","G")
    rna1 = rna2.replace("G", "C")
    return rna1
def translation(RNA):
    
    codesonne = {
    "UUU": "Phe", "UUC": "Phe",
    "UUA": "Leu", "UUG": "Leu",
    "CUU": "Leu", "CUC": "Leu", "CUA": "Leu", "CUG": "Leu",
    "AUU": "Ile", "AUC": "Ile", "AUA": "Ile",
    "AUG": "Met",  # Startcodon
    "GUU": "Val", "GUC": "Val", "GUA": "Val", "GUG": "Val",
    "UCU": "Ser", "UCC": "Ser", "UCA": "Ser", "UCG": "Ser",
    "CCU": "Pro", "CCC": "Pro", "CCA": "Pro", "CCG": "Pro",
    "ACU": "Thr", "ACC": "Thr", "ACA": "Thr", "ACG": "Thr",
    "GCU": "Ala", "GCC": "Ala", "GCA": "Ala", "GCG": "Ala",
    "UAU": "Tyr", "UAC": "Tyr",
    "UAA": "STOP", "UAG": "STOP",
    "CAU": "His", "CAC": "His",
    "CAA": "Gln", "CAG": "Gln",
    "AAU": "Asn", "AAC": "Asn",
    "AAA": "Lys", "AAG": "Lys",
    "GAU": "Asp", "GAC": "Asp",
    "GAA": "Glu", "GAG": "Glu",
    "UGU": "Cys", "UGC": "Cys",
    "UGA": "STOP",
    "UGG": "Trp",
    "CGU": "Arg", "CGC": "Arg", "CGA": "Arg", "CGG": "Arg",
    "AGU": "Ser", "AGC": "Ser",
    "AGA": "Arg", "AGG": "Arg",
    "GGU": "Gly", "GGC": "Gly", "GGA": "Gly", "GGG": "Gly",}
    Protein = []

    for i in range(0, len(RNA) - 2, 3):  
        codon = RNA[i:i+3]                  
        aminosäure = codesonne.get(codon, "?")  
        
        if aminosäure == "STOP":
            break
        
        Protein.append(aminosäure)

    return Protein
        
   
DNA = input("geben sie die DNA ein")
print("Dna = ")
print(DNA)
transkription(DNA)

print("RNA =")
print(rna1)
Protein = translation(rna1)
print("protein=")
print(Protein)
    