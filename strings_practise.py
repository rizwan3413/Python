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
stable_candidates = [item for item in tgz_files if "rc" not in item]
print("stable_candidates =", stable_candidates)

# Q4: Extract just the version number from each .tar.gz filename
#     expected output → ["2.1.0", "2.0.0-rc1", "2.1.0"]

version_numbers = [item.split("-")[2].replace(".tar.gz", "") for item in tgz_files]
print("version_numbers = ", version_numbers)

# Exercise 6 — Basic split
filename = "kernel-arm64-5.15.0.bin"
# Extract the architecture "arm64"

arch_name = filename.split("-")[1]

print(arch_name)

# Exercise 7 — Method chaining
log_entry = "   BUILD-ERROR: bitbake core-image-minimal failed   "
# Clean whitespace and extract just "bitbake core-image-minimal failed"
# (remove "BUILD-ERROR: " part)

log_without_build_error = log_entry.strip().replace("BUILD-ERROR: ","")
print(log_without_build_error)

print(log_without_build_error)
# Exercise 8 — endswith + filtering
files = [
    "vmlinux.bin",
    "rootfs.ext4",
    "rootfs.tar.gz",
    "modules.tar.gz",
    "build.log",
    "uboot.bin"
]
# Get all .bin files

bin_files = [item for item in files if item.endswith(".bin")]
print(bin_files)
# Exercise 9 — not in + list comprehension
packages = [
    "glibc-2.35",
    "busybox-1.35-dev",
    "openssl-3.0-dev",
    "kernel-5.15",
    "python3-3.11-dev"
]
# Filter out dev packages (containing "-dev")

package_without_dev = [item for item in packages if "dev" not in item]

print(package_without_dev)

# Exercise 10 — split + index
release_tag = "tenstorrent-riscv64-v3.2.1-production"
# Extract just "v3.2.1"
release_tag = release_tag.split("-")[2]
print(release_tag)
# Exercise 11 — join + slice
version_full = "tenstorrent-arm64-4.0.0-rc2.tar.gz"
# Extract full version "4.0.0-rc2" (not just "4.0.0")

version_full = version_full.split("-")[2] + "-" + version_full.split("-")[3].replace(".tar.gz","")

print(version_full)
# Exercise 12 — combine everything
build_logs = [
    "   INFO: Build started for riscv64   ",
    "   ERROR: Task do_compile failed   ",
    "   INFO: Fetching sources   ",
    "   ERROR: Missing dependency libssl   ",
    "   WARNING: Deprecated function called   "
]
# Get only ERROR lines, cleaned (no leading/trailing spaces)
# Expected → ["ERROR: Task do_compile failed", "ERROR: Missing dependency libssl"]
error_log_lines = [line.strip() for line in build_logs if "ERROR" in line]

print(error_log_lines)