#include <bits/stdc++.h>
using namespace std;

class Twitter {
    unordered_map<int, vector<pair<int, int>>> tweets; // userId -> {(time, tweetId)}
    unordered_map<int, unordered_set<int>> following;
    int timer = 0;
public:
    void postTweet(int userId, int tweetId) {
        tweets[userId].push_back({timer++, tweetId});
    }
    void follow(int followerId, int followeeId) {
        if (followerId != followeeId) following[followerId].insert(followeeId);
    }
    void unfollow(int followerId, int followeeId) {
        following[followerId].erase(followeeId);
    }
    vector<int> getNewsFeed(int userId) {
        // Max-heap K-way merge over user's + followees' sorted (newest-at-back) tweet lists!
        using Entry = tuple<int, int, int, int>; // (timestamp, tweetId, listOwnerId, idxInVec)
        priority_queue<Entry> pq;
        auto pushLatest = [&](int uid) {
            auto it = tweets.find(uid);
            if (it != tweets.end() && !it->second.empty()) {
                int last = (int)it->second.size() - 1;
                auto [t, tid] = it->second[last];
                pq.push({t, tid, uid, last});
            }
        };
        pushLatest(userId);
        for (int f : following[userId]) pushLatest(f);
        vector<int> res;
        while (!pq.empty() && (int)res.size() < 10) {
            auto [t, tid, uid, idx] = pq.top();
            pq.pop();
            res.push_back(tid);
            if (idx > 0) {
                auto [nt, ntid] = tweets[uid][idx - 1];
                pq.push({nt, ntid, uid, idx - 1});
            }
        }
        return res;
    }
};

int main() {
    Twitter tw;
    tw.postTweet(1, 2); tw.postTweet(2, 6);
    for (int x : tw.getNewsFeed(1)) cout << x << " ";
    cout << "\n";
    tw.follow(1, 2);
    for (int x : tw.getNewsFeed(1)) cout << x << " ";
    cout << "\n";
    tw.unfollow(1, 2); tw.postTweet(1, 7);
    for (int x : tw.getNewsFeed(1)) cout << x << " ";
    cout << "\n";
    return 0;
}
