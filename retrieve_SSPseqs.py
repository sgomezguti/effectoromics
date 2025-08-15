all_seqs = 'test6.fa'
ssps_list = 'SSPs_IDs.csv'

# defining object file1 to
# open tmhmm_res file in read mode
infile = open(all_seqs, 'r')
#print(infile)

with open(ssps_list, 'r') as f, open('SSPs_IDs_edited.csv', 'w') as f2:
    for line in f:
        f2.write(line if 'ID' in line else '>' + line)

SSPs_IDs = 'SSPs_IDs_edited.csv'
infile_SSPsID = open(SSPs_IDs, 'r')

SSPs_fasta_seqs = []

## Read ids and lines from files
with open(all_seqs, 'r') as seqs, open('SSPs_IDs_edited.csv', 'r') as IDs:
    ids = IDs.readlines()
    lines = seqs.readlines()

## Remove 'ID' header from CSV file
ids.remove('ID\n')

## Remove newline characters from all elements on the lists
for i in range(0, len(lines)):
    lines[i] = lines[i].rstrip('\n')
for i in range(0, len(ids)):
    ids[i] = ids[i].rstrip('\n')

fasta_SSPs = []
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

SSPs = []

for id in ids:
    if id in seqs_dic.keys():
        SSPs.append(id + '\n')
        ## Extract each line from the sequence list
        for seq in seqs_dic[id]:
            SSPs.append(seq + '\n')

#print(effectors)
with open('SSPs_sequences.fa', 'w') as SSPs_seqs:
    SSPs_seqs.writelines(SSPs)
#print(seqs_dic)

#print(fasta_effectors)


#print(count)