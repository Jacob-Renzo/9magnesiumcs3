class SocialMediaAccount:
    def __init__(self, displayName, followers):
        self.displayName = displayName
        self.followers = followers

    def gainFollowers(self, amount):
        self.followers += amount

    def displayInfo(self):
        print("Name:", self.displayName)
        print("Followers:", self.followers)


class Video:
    def __init__(self, title):
        self.title = title


class TikTokAccount(SocialMediaAccount):
    def __init__(self, username, displayName, followers, videosPosted):
        super().__init__(displayName, followers)
        self.username = username
        self.videosPosted = videosPosted
        self.videos = []

    def postVideo(self, title):
        video = Video(title)
        self.videos.append(video)
        self.videosPosted += 1

    def displayInfo(self):
        print("Username:", self.username)
        print("Name:", self.displayName)
        print("Followers:", self.followers)
        print("Videos:", self.videosPosted)


tiktok = TikTokAccount("juan_thousand", "Juan Batumbakal", 123, 2)

tiktok.gainFollowers(1000)

tiktok.displayInfo()


tiktok.postVideo("Brazillian Dance Tutorial")
tiktok.postVideo("How to Pass Pisay")

print("Videos:")
for video in tiktok.videos:
    print(video.title)
    