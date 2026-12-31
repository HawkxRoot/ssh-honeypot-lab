import getpass
import paramiko

# ask for the password, i type it by hand
password = getpass.getpass("Password: ")

# make the ssh client and trust the host key
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

# connect to my own honeypot
# change <vm-ip> and <lab-account> to your own before running
client.connect("<vm-ip>", port=2222, username="<lab-account>", password=password, look_for_keys=False, allow_agent=False)

# run one command and keep only the normal answer (number 1)
stdout = client.exec_command("whoami")[1]

# show the answer
print(stdout.read().decode())

# close
client.close()
