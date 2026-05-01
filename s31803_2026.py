# Student ID: 31803
# Date: 2026-05-01
# Simple DNA generator
import random

def generate_sequence(length: int) -> str:
   """Returns random DNA sequence."""
   nucleotides = ["A", "C", "G", "T"]
   sequence =""
   for _ in range(length):
       sequence +=random.choice(nucleotides)

   return sequence

def main():
    length = validate_positive_int("Enter sequence length: ")
    seq_id =get_sequence_id()
    description =input("Enter a description of the sequence: ")
    name = input("Enter your name: ")

    motif =input("Enter motif to search, for example ATG: ").upper()

    sequence = generate_sequence(length)
    stats = calculate_stats(sequence)

    motif_positions= find_motif(sequence, motif)
    complement_sequence=get_complement(sequence)
    reverse_complement = get_reverse_complement(sequence)
    mrna_sequence=transcribe_dna(sequence)

    sequence_with_name = insert_name(sequence, name)

    fasta_record = format_fasta(seq_id, description, sequence_with_name)

    fasta_record += format_fasta(seq_id + "_complement",
                                 "Complementary sequence",
                                 complement_sequence)

    fasta_record +=format_fasta(seq_id + "_reverse_complement",
                                 "Reverse complementary sequence",
                                 reverse_complement)

    fasta_record += format_fasta(seq_id + "_mRNA",
                                 "mRNA sequence",
                                 mrna_sequence)
    file_name = save_to_file(seq_id, fasta_record)

    print("\nGenerated sequence:")
    print(sequence)
    print("\nID:", seq_id)

    print("Description:", description)
    print("\nFASTA format:\n")
    print(fasta_record)
    print("\nSequence saved to file:", file_name)

    print("\nSequence statistics:")

    print(f"A:{stats['A']:.2f}%")
    print(f"C: {stats['C']:.2f}%")
    print(f"G: {stats['G']:.2f}%")
    print(f"T: {stats['T']:.2f}%")

    print(f"GC-content: {stats['gc_ratio_A']:.2f}%")

    print("\nMotif search:")
    print("Motif:", motif)

    if motif_positions:
        print("Positions:", motif_positions)
    else:
        print("Motif not found.")

    print("\nComplementary sequence:")
    print(complement_sequence)

    print("\nReverse complementary sequence:")
    print(reverse_complement)

    print("\nmRNA sequence:")
    print(mrna_sequence)

def validate_positive_int(prompt: str, min_val: int = 1, max_val: int = 100000) -> int:
    """Gets an integer from the user in the allowed range."""

    while True:
        user_input=input(prompt)

        try:

            value =int(user_input)
            if min_val <=value <= max_val:
                return value

            else:
                print(f"Error: value must be an integer in the range [{min_val}, {max_val}].")

        except ValueError:
            print(f"Error: value must be an integer in the range [{min_val}, {max_val}].")

def get_sequence_id() -> str:
   """Gets a sequence ID from the user.ID cannot contain whitespace"""
   while True:
       seq_id = input("Enter sequence ID: ")
       if seq_id == "":
           print("Error: ID cannot be empty.")
       elif any(char.isspace() for char in seq_id):
           print("Error: ID cannot contain whitespace.")
       else:
           return seq_id

def format_fasta(seq_id: str, description: str,
                sequence: str, line_width: int = 80) -> str:
   """Returns formatted FASTA record."""
   header =f">{seq_id}"

   if description != "":
       header += f" {description}"
   lines=[]

   for i in range(0, len(sequence), line_width):
       lines.append(sequence[i:i + line_width])
   fasta_text = header + "\n" + "\n".join(lines) + "\n"

   return fasta_text

def save_to_file(seq_id: str, fasta_record: str) -> str:
   """Saves FASTA record to a file and returns file name"""
   file_name = seq_id + ".fasta"
   with open(file_name, "w") as file:
       file.write(fasta_record)
       file.write("# EOF_1\n")

   return file_name

def calculate_stats(sequence: str) -> dict:
    """Returns sequence statistics"""

    length =len(sequence)

    a_count = sequence.count("A")
    c_count = sequence.count("C")
    g_count = sequence.count("G")
    t_count = sequence.count("T")

    stats = {
        "A": (a_count / length) * 100,
        "C": (c_count / length) * 100,
        "G": (g_count / length) * 100,
        "T": (t_count / length) * 100,
        "gc_ratio_A": ((g_count + c_count) / length) * 100
    }

    return stats

def insert_name(sequence: str, name: str) -> str:
    """Inserts name into random position in sequence"""

    position = random.randint(0, len(sequence))

    modified_sequence = (
        sequence[:position]
        + name.lower()
        + sequence[position:]
    )

    return modified_sequence

def find_motif(sequence: str, motif: str) -> list:
    """Finds all motif positions in the sequence, using 1-based indexing."""

    positions = []

    for i in range(len(sequence) - len(motif) + 1):
        if sequence[i:i + len(motif)] == motif:
            positions.append(i + 1)

    return positions

def get_complement(sequence: str) -> str:
    """Returns complementary DNA sequence"""

    complement_map = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C"
    }
    complement = ""

    for nucleotide in sequence:
        complement += complement_map[nucleotide]

    return complement

def get_reverse_complement(sequence: str) -> str:
    """Returns reverse complementary DNA sequence"""

    complement = get_complement(sequence)
    reverse_complement = complement[::-1]

    return reverse_complement

def transcribe_dna(sequence: str) -> str:
    """Converts DNA sequence into mRNA."""

    mrna = sequence.replace("T", "U")

    return mrna

if __name__ == "__main__":
   main()