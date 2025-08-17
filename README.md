### Run server 
```
python3 server.py
```
### Command to check SOCKET STATE TABLE 
```
ss -tuna  
```

### NOTES
- configurable addrress are network interfaces ip addresses and local . For all use `0.0.0.0`
```
# This gives the interfaces and ip addresses
ip addr show
```

- Recommended ports by IANA - Dynamic/Private Ports (49152-65535)

- Private IP address will typically be in a range like 192.168.x.x, 10.x.x.x, or 172.16.x.x to 172.31.x.x.  
- Public IP address will be a unique address assigned by your ISP, visible to the internet.
```
curl ifconfig.me
```