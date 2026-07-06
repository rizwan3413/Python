# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
#Strings Exercises
#==================#
#functions
#1. string.replace(source_str,dest_str)
#2. string.split()
#3. string.endswith()
#4 strip()( strip leading and trailing spaces from a string)
#Clean- (split(), replace(), strip())
#4  "keyword" in string ( check something something in string)
#5 Filter lists [x for x in list if condition]
#result = [item for item in collection if condition]
#         ^^^^     ^^^^        ^^^^^^^^^^    ^^^^^^^^^
#         what    loop var     where to loop  filter
#         to keep
artifacts = [

    "tenstorrent-riscv64-2.1.0.tar.gz",
    "tenstorrent-riscv64-2.1.0.manifest",
    "tenstorrent-riscv64-2.0.0-rc1.tar.gz",
    "tenstorrent-arm64-2.1.0.tar.gz",
    "build.log",
    "release_notes.txt"
]
# Q1: Get only .tar.gz files
tgz_files = [item for item in artifacts if item.endswith(".tar.gz")]

print("tgz_files =",tgz_files)

# Q2: Get only riscv64 files
riscv64_containing_files = [line for line in artifacts if "riscv64" in line]

print("riscv64 containing files = ", riscv64_containing_files)


# Q3: Get only stable releases (no "rc") that are .tar.gz
stable_candidates = [item for item in tgz_files if not "rc" in item]
print("stable_candidates =", stable_candidates)

# Q4: Extract just the version number from each .tar.gz filename
#     expected output → ["2.1.0", "2.0.0-rc1", "2.1.0"]

version_numbers = [item.split("-")[2].replace(".tar.gz", "") for item in tgz_files]
print("version_numbers = ", version_numbers)


