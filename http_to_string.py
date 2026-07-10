import re


SPECIAL_CHARACTERS = {">", "<", ";", '"', "=", "-", "'"}
SQL_KEYWORDS = ("SELECT", "OR", "UNION", "DROP", "INSERT", "DELETE")


def extract_features_from_http(http_request):
	http_request = str(http_request)
	feature_counts = {
		"special_characters": sum(1 for character in http_request if character in SPECIAL_CHARACTERS),
		"length": len(http_request),
		"sql_keywords": len(re.findall(rf"\b(?:{'|'.join(SQL_KEYWORDS)})\b", http_request, flags=re.IGNORECASE)),
	}
	return feature_counts


if __name__ == "__main__":
	request_with_sql = "GET /login?user=admin' OR 1=1 UNION SELECT * FROM users; DROP TABLE users; HTTP/1.1"
	request_without_sql = "GET /home HTTP/1.1"

	print("Request with SQL-like content:")
	print(extract_features_from_http(request_with_sql))
	print()
	print("Request without SQL-like content:")
	print(extract_features_from_http(request_without_sql))
