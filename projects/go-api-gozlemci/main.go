package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"os"
	"sync"
	"time"
)

type Result struct {
	URL        string `json:"url"`
	StatusCode int    `json:"statusCode"`
	Ok         bool   `json:"ok"`
	LatencyMS  int64  `json:"latencyMs"`
}

func check(url string) Result {
	start := time.Now()
	client := http.Client{Timeout: 5 * time.Second}
	resp, err := client.Get(url)
	if err != nil {
		return Result{URL: url, StatusCode: 0, Ok: false, LatencyMS: time.Since(start).Milliseconds()}
	}
	defer resp.Body.Close()
	ok := resp.StatusCode >= 200 && resp.StatusCode < 400
	return Result{URL: url, StatusCode: resp.StatusCode, Ok: ok, LatencyMS: time.Since(start).Milliseconds()}
}

func main() {
	urls := os.Args[1:]
	if len(urls) == 0 {
		urls = []string{"https://example.com", "https://httpbin.org/status/200"}
	}

	results := make([]Result, len(urls))
	var wg sync.WaitGroup
	for i, url := range urls {
		wg.Add(1)
		go func(idx int, u string) {
			defer wg.Done()
			results[idx] = check(u)
		}(i, url)
	}
	wg.Wait()

	payload, _ := json.MarshalIndent(results, "", "  ")
	fmt.Println(string(payload))
}
