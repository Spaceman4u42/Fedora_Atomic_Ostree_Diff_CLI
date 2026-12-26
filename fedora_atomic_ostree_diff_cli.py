def main():
 import os,json
 print(json.dumps(dict(tool='Fedora_Atomic_Ostree_Diff_CLI',load=os.getloadavg())))
if __name__=="__main__": main()
