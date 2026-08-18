from solution import Solution


def is_valid_order(order, numCourses, prerequisites):
    if len(order) != numCourses:
        return False

    position = {course: i for i, course in enumerate(order)}

    for course, prerequisite in prerequisites:
        if position[prerequisite] > position[course]:
            return False

    return True


def test_simple_prerequisite():
    numCourses = 2
    prerequisites = [[1, 0]]

    order = Solution().findOrder(numCourses, prerequisites)

    assert is_valid_order(order, numCourses, prerequisites)


def test_cycle():
    numCourses = 2
    prerequisites = [
        [1, 0],
        [0, 1]
    ]

    assert Solution().findOrder(numCourses, prerequisites) == []


def test_multiple_prerequisites():
    numCourses = 4
    prerequisites = [
        [1, 0],
        [2, 0],
        [3, 1],
        [3, 2]
    ]

    order = Solution().findOrder(numCourses, prerequisites)

    assert is_valid_order(order, numCourses, prerequisites)


def test_no_prerequisites():
    numCourses = 3
    prerequisites = []

    order = Solution().findOrder(numCourses, prerequisites)

    assert is_valid_order(order, numCourses, prerequisites)


def test_long_cycle():
    numCourses = 4
    prerequisites = [
        [1, 0],
        [2, 1],
        [3, 2],
        [0, 3]
    ]

    assert Solution().findOrder(numCourses, prerequisites) == []


if __name__ == "__main__":
    test_simple_prerequisite()
    test_cycle()
    test_multiple_prerequisites()
    test_no_prerequisites()
    test_long_cycle()

    print("All tests passed!")
