# Advanced Class Relationships

## Previous Activities

[classAttrib](classAttributesMethods.md)

[classRel](classRelationships.md)

## Existing System Description

The existing system contains TikTokAccount and FacebookAccount classes.
In Part III, the two classes were connected using an association relationship.
The system allows social media accounts to store account information and perform
actions such as updating profiles and gaining followers.

## Inheritance Relationship

Parent: SocialMediaAccounts

Children:
- TikTokAccount
- FacebookAccount

Explanation:

TikTokAccount and FacebookAccount are types of SocialMediaAccount.
They share common attributes such as displayName and followers and common
methods such as gainFollowers(), updateProfile(), and displayInfo().

## Inheritance UML

![Inheritance](images/inheritanceDiagram.png)

## Composition/Aggregation

Relationship: Composition

Whole: TikTokAccount

Part: Video

Explanation:

TikTokAccount has a strong HAS-A relationship with Video.
The TikTokAccount creates Video objects when the postVideo() method is called.
The Video objects are stored inside the TikTokAccount, this represents ownership.

## Advanced UML Diagram

![Advanced UML](images/advancedClassDiagram.png)

## Python Implementation

[Source Code](advancedRelationships.py)

## Test Run

![Test](images/advancedTestRun.png)

## Object Diagram

![Objects](images/advancedObjectDiagram.png)

## Reflection

### 1. Why did you choose your inheritance relationship?

The inheritance relationship was chosen because TikTokAccount and FacebookAccount
are both types of social media accounts. They share common characteristics such
as displayName and followers, as well as common behaviors such as gaining
followers, updating a profile, and displaying account information. The child
classes can then add features specific to their respective platforms.

### 2. How did inheritance reduce duplicate code?

Inheritance reduced duplicate code by moving the common attributes and methods
into the SocialMediaAccount parent class. The displayName and followers
attributes are initialized by the parent constructor, while gainFollowers(),
updateProfile(), and displayInfo() are also provided by the parent. TikTokAccount
and FacebookAccount can reuse these features instead of defining the same code
separately. 

### 3. Why is your HAS-A relationship Composition or Aggregation?

The HAS-A relationship between TikTokAccount and Video is Composition because
the TikTokAccount creates the Video objects itself. When the postVideo() method
is called, a new Video object is created and stored inside the TikTokAccount.
The Video is therefore modeled as a part owned by the TikTokAccount. 

### 4. What is the difference between Association from Part III and the advanced relationship you implemented?

The association from Part III connected TikTokAccount and FacebookAccount
because the two objects could be linked to each other. Neither object was
modeled as a part that was owned by the other. In Part IV, composition between
TikTokAccount and Video represents stronger ownership because TikTokAccount
creates and stores its Video objects. Inheritance is also different because it
represents an IS-A relationship rather than simply connecting two independent
objects.

### 5. How does your design follow the DRY principle?

The design follows the DRY principle by placing shared social media features
in the SocialMediaAccount parent class. Instead of repeating displayName,
followers, gainFollowers(), updateProfile(), and displayInfo() in both
TikTokAccount and FacebookAccount, these features are implemented once and
inherited by the child classes. The child classes only contain features that are specific to
them.