// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;
contract StudentRecords {
    struct Student { uint256 id; string name; uint8 age; }
    Student[] private students;
    event StudentAdded(uint256 indexed id, string name);
    event FallbackCalled(address indexed sender, uint256 value);
    function addStudent(uint256 id, string calldata name, uint8 age) external { students.push(Student(id, name, age)); emit StudentAdded(id, name); }
    function getStudent(uint256 index) external view returns (uint256, string memory, uint8) { require(index < students.length, "Invalid index"); Student storage s = students[index]; return (s.id, s.name, s.age); }
    function getStudentCount() external view returns (uint256) { return students.length; }
    receive() external payable { emit FallbackCalled(msg.sender, msg.value); }
    fallback() external payable { emit FallbackCalled(msg.sender, msg.value); }
}
