import pandas as pd
input_file="negative_kunitz.search"
output_file="negative_clean.csv"

records=[]

with open(input_file,"r") as f: 
		for line in f:
			if line.startswith("#"):
					continue
			line=line.strip()
			if not line:
				continue
			
			parts=line.split()
		
			seqID=parts[0]
			E_value=(parts[4])
			bits_Score=(parts[5])
			label=0
			#print(seqID,"e_value",E_value,"bits score: ",bits_Score)

			records.append({"seqID":seqID, "bitScore":bits_Score, "evalue":E_value,
					"label":label})
		df=pd.DataFrame(records)
		df.to_csv(output_file,index=False)
		print(df.head())
		print("\nSavedto : ",output_file)
