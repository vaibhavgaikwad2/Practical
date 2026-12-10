// Assignment 4: Student data using structs, arrays, and fallback.
 // SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract StudentRecords {
    struct Student { uint256 id; string name; uint8 age; string course; }
    Student[] private students;
    mapping(uint256 => uint256) private indexPlusOne;

    event StudentAdded(uint256 indexed id, string name);
    event FallbackCalled(address indexed sender, uint256 value);

    function addStudent(uint256 id, string calldata name, uint8 age, string calldata course) external {
        require(indexPlusOne[id] == 0, "Student ID already exists");
        students.push(Student(id, name, age, course));
        indexPlusOne[id] = students.length;
        emit StudentAdded(id, name);
    }

    function getStudent(uint256 id) external view returns (uint256, string memory, uint8, string memory) {
        require(indexPlusOne[id] != 0, "Student not found");
        Student storage s = students[indexPlusOne[id] - 1];
        return (s.id, s.name, s.age, s.course);
    }

    function updateStudent(uint256 id, string calldata name, uint8 age, string calldata course) external {
        require(indexPlusOne[id] != 0, "Student not found");
        Student storage s = students[indexPlusOne[id] - 1];
        s.name = name; s.age = age; s.course = course;
    }

    function deleteStudent(uint256 id) external {
        require(indexPlusOne[id] != 0, "Student not found");
        uint256 index = indexPlusOne[id] - 1;
        uint256 last = students.length - 1;
        if (index != last) {
            Student memory moved = students[last];
            students[index] = moved;
            indexPlusOne[moved.id] = index + 1;
        }
        students.pop();
        delete indexPlusOne[id];
    }

    function studentCount() external view returns (uint256) { return students.length; }

    // Receives plain Ether / unmatched calls. No Ether is required for this practical.
    receive() external payable { emit FallbackCalled(msg.sender, msg.value); }
    fallback() external payable { emit FallbackCalled(msg.sender, msg.value); }
}
