
class Solution {
public:
    long long maximumSaleItems(vector<vector<int>>& items, int budget) {
        int n = items.size();

        // Find maximum factor and minimum price
        int maxFactor = 0;
        long long minPrice = LLONG_MAX;

        for (auto &item : items) {
            maxFactor = max(maxFactor, item[0]);
            minPrice = min(minPrice, (long long)item[1]);
        }

        // Count frequency of each factor
        vector<int> freq(maxFactor + 1, 0);

        for (auto &item : items) {
            freq[item[0]]++;
        }

        // Calculate bonus opportunities for each item
        vector<pair<long long, long long>> bonus;

        for (auto &item : items) {
            int factor = item[0];
            long long price = item[1];

            long long count = 0;

            for (int j = factor; j <= maxFactor; j += factor) {
                count += freq[j];
            }

            count--; // Exclude the item itself

            // Keep only useful bonus purchases
            if (count > 0 && price <= 2 * minPrice) {
                bonus.push_back({price, count});
            }
        }

        // Cheapest bonus purchases first
        sort(bonus.begin(), bonus.end());

        long long remaining = budget;
        long long answer = 0;

        // Buy bonus copies
        for (auto &[price, count] : bonus) {
            long long take = min(count, remaining / price);

            answer += 2 * take;
            remaining -= take * price;
        }

        // Buy normal copies using remaining budget
        answer += remaining / minPrice;

        return answer;
    }
};
