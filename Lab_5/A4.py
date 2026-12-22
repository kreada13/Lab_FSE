def decode_rle(sequence):
    result = ""
    count = ""
    for ch in sequence:
        if ch.isdigit():
            count += ch
        else:
            if count:
                result += ch * int(count)
                count = ""
            else:
                result += ch
    return result
def load_sequences(filename):
    proteins = {}
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split("\t")
            if len(parts) >= 3:
                name = parts[0].strip()
                organism = parts[1].strip()
                chain = decode_rle(parts[2].strip())
                proteins[name] = [organism, chain]
    return proteins
def op_search(proteins, query):
    header = "organism                 protein\n"
    matches = []
    for name, data in proteins.items():
        if query in data[1]:
            matches.append(f"{data[0]:<25}{name}")
    if not matches:
        return header + "NOT FOUND"
    return header + "\n".join(matches)
def op_diff(proteins, name1, name2):
    missing = []
    if name1 not in proteins:
        missing.append(name1)
    if name2 not in proteins:
        missing.append(name2)
    if missing:
        return "amino-acids difference:\nMISSING:   " + "   ".join(missing)
    seq1 = proteins[name1][1]
    seq2 = proteins[name2][1]
    min_len = min(len(seq1), len(seq2))
    diffs = abs(len(seq1) - len(seq2))
    for i in range(min_len):
        if seq1[i] != seq2[i]:
            diffs += 1
    return f"amino-acids difference:\n{diffs}"
def op_mode(proteins, name):
    if name not in proteins:
        return f"amino-acid occurs:\nMISSING:   {name}"
    seq = proteins[name][1]
    best_aa = ""
    best_count = 0
    for aa in sorted(set(seq)):
        count = seq.count(aa)
        if count > best_count:
            best_count = count
            best_aa = aa
    return f"amino-acid occurs:\n{best_aa:<11}{best_count}"
def process_commands(proteins, commands_file, output_file, student_name):
    sep = "-" * 74
    with open(commands_file, "r", encoding="utf-8") as fin, \
         open(output_file, "w", encoding="utf-8") as fout:
        fout.write(f"{student_name}\nGenetic Searching\n{sep}\n")
        number = 1
        for line in fin:
            parts = line.strip().split("\t")
            if not parts or not parts[0]:
                continue
            cmd = parts[0].strip()
            num_str = str(number).zfill(3)
            if cmd == "search" and len(parts) >= 2:
                query = decode_rle(parts[1].strip())
                header = f"{num_str}   search   {query}"
                body = op_search(proteins, query)
            elif cmd == "diff" and len(parts) >= 3:
                p1, p2 = parts[1].strip(), parts[2].strip()
                header = f"{num_str}   diff   {p1}   {p2}"
                body = op_diff(proteins, p1, p2)
            elif cmd == "mode" and len(parts) >= 2:
                p = parts[1].strip()
                header = f"{num_str}   mode   {p}"
                body = op_mode(proteins, p)
            else:
                continue
            fout.write(f"{header}\n{body}\n{sep}\n")
            number += 1
if __name__ == "__main__":
    name = input("Введите имя и фамилию: ").strip()
    if not name:
        name = "Ivan Ivanov"
    proteins_data = load_sequences("sequences.txt")
    process_commands(proteins_data, "commands.txt", "genedata.txt", name)