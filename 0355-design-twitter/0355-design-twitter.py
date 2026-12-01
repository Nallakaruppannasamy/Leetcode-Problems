from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        users = self.following[userId] | {userId}
        max_heap = []
        
        for uid in users:
            if self.tweets[uid]:
                idx = len(self.tweets[uid]) - 1
                timestamp, tweet_id = self.tweets[uid][idx]
                heapq.heappush(max_heap, (-timestamp, tweet_id, uid, idx))
                
        feed = []
        while max_heap and len(feed) < 10:
            _, tweet_id, uid, idx = heapq.heappop(max_heap)
            feed.append(tweet_id)
            if idx > 0:
                prev_time, prev_tweet_id = self.tweets[uid][idx - 1]
                heapq.heappush(max_heap, (-prev_time, prev_tweet_id, uid, idx - 1))
                
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)