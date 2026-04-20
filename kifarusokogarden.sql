-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Generation Time: Mar 09, 2026 at 10:15 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.1.25

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `kifarusokogarden`
--

-- --------------------------------------------------------

--
-- Table structure for table `gymequpiment`
--

CREATE TABLE `gymequpiment` (
  `id` int(11) NOT NULL,
  `name` varchar(100) DEFAULT NULL,
  `brand` varchar(100) DEFAULT NULL,
  `category` varchar(100) DEFAULT NULL,
  `weight` decimal(10,0) DEFAULT NULL,
  `price` decimal(10,0) DEFAULT NULL,
  `stock` int(11) DEFAULT NULL,
  `photo` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `gymequpiment`
--

INSERT INTO `gymequpiment` (`id`, `name`, `brand`, `category`, `weight`, `price`, `stock`, `photo`) VALUES
(1, 'weights', 'nike', 'hands', 10, 300, 20, 'buffalo-235382_1280.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `product_details`
--

CREATE TABLE `product_details` (
  `product_id` int(50) NOT NULL,
  `product_name` varchar(255) DEFAULT NULL,
  `product_description` varchar(255) DEFAULT NULL,
  `product_cost` int(50) DEFAULT NULL,
  `product_photo` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `product_details`
--

INSERT INTO `product_details` (`product_id`, `product_name`, `product_description`, `product_cost`, `product_photo`) VALUES
(27, 'apple', 'have a nice banana', 30, 'african-buffalo-1285217_1280.jpg'),
(28, 'banana', 'good bananas', 30, 'gerardo-mr-pQrXggKVvzI-unsplash.jpg'),
(29, 'pears', 'good pears', 30, 'buffalo-235382_1280.jpg'),
(30, 'bedings', 'good pears', 30, 'screen1.jpg'),
(31, 'slide', 'good pears', 30, 'slide1.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `user_id` int(50) NOT NULL,
  `username` varchar(255) DEFAULT NULL,
  `email` varchar(255) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `phone` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`user_id`, `username`, `email`, `password`, `phone`) VALUES
(12, 'Nick', 'nick@gmail.com', '1234', '0726917857 '),
(13, 'Dexter_quanofficial', 'dexter@gmail.com', '5423', '0728786560'),
(14, 'kilonzo', 'kilonzo@gmail.com', '6577698', '0753645767'),
(15, 'sam', 'sam@gmail.com', '13255776', '0754544664'),
(16, 'vivian', 'viv@gmail.com', '546576', '0754657765'),
(17, 'everlyne', 'everlyne@gmail.com', '085655443', '0756558789'),
(18, 'james', 'james@gmail.com', '2443675486', '0709767954'),
(19, 'Natasha', 'nat@gmail.com', '2446587', '0756241561'),
(20, 'jeremy', 'jeremy@gmail.com', '35476687', '0754365659'),
(21, 'victor', 'victor@gmail.com', '759875498765', '0768765609');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `gymequpiment`
--
ALTER TABLE `gymequpiment`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `product_details`
--
ALTER TABLE `product_details`
  ADD PRIMARY KEY (`product_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`user_id`);

-- AUTO_INCREMENT for table `product_details`
--
ALTER TABLE `product_details`
  MODIFY `product_id` int(50) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=32;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `user_id` int(50) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=23;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
