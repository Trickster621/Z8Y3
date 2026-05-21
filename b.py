# 1. Set your target subreddit
SUBREDDIT="YourTargetSubreddit"
# 2. Create folder structure
mkdir -p "$SUBREDDIT/data" "$SUBREDDIT/scripts"
# 3. Fetch data
curl -s -A "Mozilla/5.0" "https://www.reddit.com/r/$SUBREDDIT/top/.json?t=all&limit=100" > "$SUBREDDIT/data/top-posts-all-time.json"
curl -s -A "Mozilla/5.0" "https://www.reddit.com/r/$SUBREDDIT/hot/.json?limit=100" > "$SUBREDDIT/data/hot-posts.json"
curl -s -A "Mozilla/5.0" "https://www.reddit.com/r/$SUBREDDIT/new/.json?limit=100" > "$SUBREDDIT/data/new-posts.json"
# 4. Copy and run scripts (see docs/REPLICATION-GUIDE.md)
