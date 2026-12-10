#!/bin/bash
cd "$(dirname "$0")"
/c/MAMP/bin/mysql/bin/mysql -uroot -proot -P3306 < expensetracker_pro.sql
