#include <iostream>
#include <vector>
#include <queue>
#include <utility>

using namespace std;

const int INF = 2009000999;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);

    int num;
    if (!(cin >> num)) return 0;

    for (int i = 0; i < num; ++i) {
        int n, m;
        cin >> n >> m;

        vector<vector<pair<int, int>>> adj(n);

        for (int j = 0; j < m; ++j) {
            int u, v, w;
            cin >> u >> v >> w;
            adj[u].push_back({v, w});
            adj[v].push_back({u, w});
        }

        int start;
        cin >> start;

        vector<int> dist(n, INF);
        dist[start] = 0;
        vector<bool> used(n, false);
        
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> heap;
        heap.push({0, start});

        while (!heap.empty()) {
            int d = heap.top().first;
            int v = heap.top().second;
            heap.pop();

            if (d > dist[v]) continue;
            
            if (used[v]) continue;
            used[v] = true;

            for (auto edge : adj[v]) {
                int to = edge.first;
                int w = edge.second;

                if (d + w < dist[to]) {
                    dist[to] = d + w;
                    heap.push({dist[to], to});
                }
            }
        }

        for (int j = 0; j < n; ++j) {
            cout << dist[j] << (j == n - 1 ? "" : " ");
        }
        cout << "\n";
    }

    return 0;
}