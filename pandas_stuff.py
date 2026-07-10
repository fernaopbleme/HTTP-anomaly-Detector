import pandas as pd

from http_to_string import extract_features_from_http


def http_requests_to_dataframe(http_requests):
	rows = []

	for http_request in http_requests:
		features = extract_features_from_http(http_request)
		rows.append(
			{
				"http_request": str(http_request),
				"length": features["length"],
				"sql_keywords": features["sql_keywords"],
				"special_characters": features["special_characters"],
			}
		)

	return pd.DataFrame(rows, columns=["http_request", "length", "sql_keywords", "special_characters"])


if __name__ == "__main__":
	mock_requests = [
		"GET /home HTTP/1.1",
		"GET /login?user=admin' OR 1=1 UNION SELECT * FROM users; HTTP/1.1",
		"POST /search?q=test&sort=asc HTTP/1.1",
	]

	df = http_requests_to_dataframe(mock_requests)
	print(df.to_string(index=False))

	print("\nSingle request example:")
	print(http_requests_to_dataframe(["GET /api/items HTTP/1.1"]).to_string(index=False))
