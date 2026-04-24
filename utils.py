def get_risk(port):
    risks = {
        21: ("High", "FTP - कमजोर authentication"),
        22: ("Medium", "SSH - Brute force possible"),
        23: ("High", "Telnet - Not secure"),
        25: ("Medium", "SMTP - Spam relay risk"),
        80: ("Low", "HTTP - सामान्य web traffic"),
        443: ("Low", "HTTPS - Secure"),
    }

    return risks.get(port, ("Unknown", "No data"))