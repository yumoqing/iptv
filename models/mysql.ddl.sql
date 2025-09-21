
-- ./badchannels.xlsx





drop table if exists badchannels;
CREATE TABLE badchannels
(

  `id` VARCHAR(32)   comment 'id',
  `channelid` VARCHAR(32)   comment '频道id',
  `errorcode` VARCHAR(10)   comment '错误代码'


,primary key(id)


)
engine=innodb 
default charset=utf8 
comment '坏频道'
;



