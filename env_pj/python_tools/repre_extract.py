import sys 

in1=sys.argv[1]
in2=sys.argv[2]
seq_f=open(in1,'r')
id_f=open(in2,'r')
PDb_ids=[]
lines01=id_f.readlines()
for line01 in lines01:
    #print(line.strip())
    PDb_ids.append(line01.strip())
print(PDb_ids)

seq_dict = {}

current_id = None
current_seq = []
lines=seq_f.readlines()
for line in lines:
    line=line.strip()
    if line.startswith(">"):
        # Save previous sequence
        if current_id is not None:
            seq_dict[current_id] = "".join(current_seq)

        # Extract pdb id
        current_id = line[1:].split()[0]
        current_seq = []
    else:
        current_seq.append(line)

# Save last sequence
if current_id is not None:
    seq_dict[current_id] = "".join(current_seq)

# Write representatives
with open("representatives.fasta", "w") as out:
    for pdb_id in PDb_ids:
        if pdb_id in seq_dict:
            out.write(f">{pdb_id}\n")
            out.write(seq_dict[pdb_id] + "\n")