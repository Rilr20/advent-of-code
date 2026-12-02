<?php

namespace AdventOfCode\Template;

class node {
    public $position = "";
    public $connection;

    function set_pos($position) {
        $this->position = $position;
    }
    function set_connection($con) {
        $this->connection=$con; 
    }
}

function part1($file):int {
    $rows = explode("\n", $file);
    // $checked = [];
    $nodeList = [];
    foreach ($rows as $row) {
        $shortLength = [];
        $currNode = new node();
        $currNode->set_pos($row);
        foreach ($rows as $row2) {
            if ($row != $row2) {
                // straight line distance
                /**
                 * 2D - d(p,q) = sqrt( (p1-q1)^2+(p2-q2)^2     )
                 * 3D - d(p,q) = sqrt( (p1-q1)^2 + (p2-q2)^2+(p3-q3)^2      )
                 */
                $point = explode(",", $row);
                $qoint = explode(",", $row2);

                $distance = sqrt(pow(($point[0]-$qoint[0]),2)+pow(($point[1]-$qoint[1]),2)+pow(($point[2]-$qoint[2]),2));
                array_push($shortLength,[$distance, [$row,$row2]]);
            }
        }
        // var_dump($shortLength);
        usort($shortLength, function ($a, $b) {
            return $a[0] <=> $b[0];
        });
        // find the node with position of shortlength[1][1]
        $currNode->connection[$shortLength[1][1]];
        array_push($nodeList, $currNode);



        // break;
    }
    var_dump($shortLength);

    return 0;
}

function part2($file):int {
    return 0;
}