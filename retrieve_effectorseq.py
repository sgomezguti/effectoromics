all_seqs = 'test6.fa'
effector_list = 'SignalP_TMHMM_Phob_TargetP_EffectorP_results.csv'

# defining object file1 to
# open tmhmm_res file in read mode
infile = open(all_seqs, 'r')
print(infile)

with open(effector_list, 'r') as f, open('effectors_IDs.csv', 'w') as f2:
    for line in f:
        f2.write(line if 'ID' in line else '>' + line)

effector_IDs = 'effectors_IDs.csv'
infile_effectorID = open(effector_IDs, 'r')

effector_fasta_seqs = []

## Read ids and lines from files
with open(all_seqs, 'r') as seqs, open('effectors_IDs.csv', 'r') as IDs:
    ids = IDs.readlines()
    lines = seqs.readlines()

## Remove 'ID' header from CSV file
ids.remove('ID\n')

## Remove newline characters from all elements on the lists
for i in range(0, len(lines)):
    lines[i] = lines[i].rstrip('\n')
for i in range(0, len(ids)):
    ids[i] = ids[i].rstrip('\n')

fasta_effectors = []
#print(ids)
#print(lines)

seqs_dic = {}
count = 0
#for line in lines:
#    if line in ids:
#        fasta_effectors.append(line)
#        while not line.startswith('>'):
#            fasta_effectors.append(line)
#            count += 1

key_name = ''

for line in lines:
    if not line.find('>'):
        seqs_dic[line] = []
        key_name = line
    else:
        seqs_dic[key_name].append(line)

effectors = []

for id in ids:
    if id in seqs_dic.keys():
        effectors.append(id + '\n')
        ## Extract each line from the sequence list
        for seq in seqs_dic[id]:
            effectors.append(seq + '\n')

#print(effectors)
with open('effector_sequences.fa', 'w') as effector_seqs:
    effector_seqs.writelines(effectors)
#print(seqs_dic)

#print(fasta_effectors)


#print(count)