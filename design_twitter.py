import heapq

class Twitter:

    def __init__(self):
        self.followees = {} 
        self.posts = {} 
        self.timestamp = 0
        self.counter = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts.setdefault(userId, []).append((self.timestamp, tweetId))
        self.timestamp += 1

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followees.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.followees:
            self.followees[followerId].discard(followeeId)

    def getNewsFeed(self, userId: int) -> list[int]:
        followee_ids = self.followees.get(userId, set())
        candidates = [userId] + list(followee_ids)
        
        heap = []
        for uid in candidates:
            post_list = self.posts.get(uid, [])
            
            if post_list:
                idx = len(post_list) - 1
                ts, tid = post_list[idx]
                heapq.heappush(heap, (-ts, uid, idx))

        result = []
        while heap and len(result) < 10:
            neg_ts, uid, idx = heapq.heappop(heap)
            ts, tid = self.posts[uid][idx]
            result.append(tid)

            new_idx = idx - 1
            if new_idx >= 0:
                new_ts, new_tid = self.posts[uid][new_idx]
                heapq.heappush(heap, (-new_ts, uid, new_idx))

        return result
