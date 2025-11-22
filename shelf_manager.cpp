// shelf_manager.cpp
#include <bits/stdc++.h>
using namespace std;

struct Step {
    int step;
    string request;
    string status; // "HIT" or "MISS"
    string removed; // empty if none
    vector<string> shelf; // oldest -> newest
};

int main(int argc, char** argv) {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    if (argc < 4) {
        cerr << "Usage: " << argv[0] << " <capacity> LRU <req1> <req2> ...\n";
        return 1;
    }

    int capacity = stoi(argv[1]);
    string alg = argv[2];
    vector<string> requests;
    for (int i = 3; i < argc; ++i) requests.push_back(string(argv[i]));

    // LRU implementation: shelf represented as list (oldest -> newest), map to iterators
    list<string> shelf;
    unordered_map<string, list<string>::iterator> pos;

    vector<Step> steps;
    int hits = 0, misses = 0;
    int step_no = 0;

    for (auto &req : requests) {
        ++step_no;
        Step s;
        s.step = step_no;
        s.request = req;
        s.removed = "";

        auto it = pos.find(req);
        if (it != pos.end()) {
            // HIT: move this item to be most-recent (back)
            s.status = "HIT";
            ++hits;
            // move to back
            shelf.erase(it->second);
            shelf.push_back(req);
            auto list_it = shelf.end(); --list_it;
            pos[req] = list_it;
        } else {
            // MISS
            s.status = "MISS";
            ++misses;
            if ((int)shelf.size() < capacity) {
                // free slot
                shelf.push_back(req);
                auto list_it = shelf.end(); --list_it;
                pos[req] = list_it;
            } else {
                // full -> evict least recently used (front)
                if (!shelf.empty()) {
                    string evicted = shelf.front();
                    s.removed = evicted;
                    pos.erase(evicted);
                    shelf.pop_front();
                }
                shelf.push_back(req);
                auto list_it = shelf.end(); --list_it;
                pos[req] = list_it;
            }
        }

        // capture shelf state oldest -> newest
        s.shelf.clear();
        for (auto &x : shelf) s.shelf.push_back(x);
        steps.push_back(s);
    }

    // Final shelf vector
    vector<string> final_shelf;
    for (auto &x : shelf) final_shelf.push_back(x);

    // Print human-readable trace (useful in expander)
    for (auto &stp : steps) {
        cout << "Step " << stp.step << ": request=" << stp.request
             << ", status=" << stp.status;
        if (!stp.removed.empty()) cout << ", removed=" << stp.removed;
        cout << ", shelf=[";
        for (size_t i = 0; i < stp.shelf.size(); ++i) {
            if (i) cout << " ";
            cout << stp.shelf[i];
        }
        cout << "]\n";
    }

    // Build JSON (manual, safe since inputs are IDs without quotes normally)
    // But we must escape strings properly in case titles used; we'll do simple escaping.
    auto escape = [](const string &s)->string {
        string out;
        for (char c : s) {
            if (c == '\\\\') out += "\\\\\\\\";
            else if (c == '\"') out += "\\\\\"";
            else if (c == '\n') out += "\\\\n";
            else out += c;
        }
        return out;
    };

    cout << "JSON: {";
    cout << "\"capacity\":" << capacity << ",";
    cout << "\"total_requests\":" << requests.size() << ",";
    cout << "\"hits\":" << hits << ",";
    cout << "\"misses\":" << misses << ",";
    double hit_ratio = requests.empty() ? 0.0 : (double)hits / (double)requests.size();
    cout << "\"hit_ratio\":" << fixed << setprecision(4) << hit_ratio << ",";

    // steps
    cout << "\"steps\":[";
    for (size_t i = 0; i < steps.size(); ++i) {
        auto &stp = steps[i];
        cout << "{";
        cout << "\"step\":" << stp.step << ",";
        cout << "\"request\":\"" << escape(stp.request) << "\",";
        cout << "\"status\":\"" << stp.status << "\",";
        if (!stp.removed.empty())
            cout << "\"removed\":\"" << escape(stp.removed) << "\",";
        else
            cout << "\"removed\":null,";
        cout << "\"shelf\":[";
        for (size_t j = 0; j < stp.shelf.size(); ++j) {
            cout << "\"" << escape(stp.shelf[j]) << "\"";
            if (j + 1 < stp.shelf.size()) cout << ",";
        }
        cout << "]";
        cout << "}";
        if (i + 1 < steps.size()) cout << ",";
    }
    cout << "],";

    // final shelf
    cout << "\"final_shelf\":[";
    for (size_t i = 0; i < final_shelf.size(); ++i) {
        cout << "\"" << escape(final_shelf[i]) << "\"";
        if (i + 1 < final_shelf.size()) cout << ",";
    }
    cout << "]";
    cout << "}\n";

    return 0;
}
