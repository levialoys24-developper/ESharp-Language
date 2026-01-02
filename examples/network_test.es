use network.get_ip
use device.info
import remote

fn test_features() {
    let ip = get_ip();
    let sys_info = info();
    
    print("--- E# Network & Device Test ---");
    print("Adresse IP locale:");
    print(ip);
    print("Système détecté:");
    print(sys_info["system"]);
    
    print("Test de commande à distance (simulation):");
    let res = remote.ssh_exec("192.168.1.1", "admin", "uptime");
    print(res);
}

test_features()
